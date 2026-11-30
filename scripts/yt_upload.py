#!/usr/bin/env python3
"""Upload a finished Short to YouTube through the YouTube Data API v3.

Credentials come from environment variables (set them in the cloud environment's
settings, never in git or chat):
    YT_CLIENT_ID, YT_CLIENT_SECRET            one Google Cloud OAuth client for every channel
    YT_REFRESH_TOKEN                          default channel
    YT_REFRESH_TOKEN_<NAME>                   one per extra channel, used with --channel <name>
                                              (e.g. YT_REFRESH_TOKEN_BLOCKY -> --channel blocky)
Scopes when making a token in the OAuth Playground: youtube.upload (+ youtube.readonly to let
--check-auth print the channel name).

Metadata comes from a JSON file (one per video, e.g. inside-impossible/videos/<slug>/upload.json):
    {
      "title": "...",                 # <= 100 chars
      "description": "...",           # <= 5000 chars, credits block included
      "tags": ["shorts", "science"],  # plain keywords, no '#'
      "category_id": "28",            # 28 = Science & Technology (default)
      "synthetic_media": false        # true = disclose realistic altered/synthetic content
    }

Usage:
    python3 scripts/yt_upload.py out/video.mp4 --meta inside-impossible/videos/006-x/upload.json
    python3 scripts/yt_upload.py out/video.mp4 --meta m.json --privacy private --publish-at 2026-12-01T17:00:00Z
    python3 scripts/yt_upload.py out/video.mp4 --meta m.json --dry-run     # check everything, upload nothing
    python3 scripts/yt_upload.py --check-auth                              # only test the credentials
    python3 scripts/yt_upload.py --check-auth --channel blocky             # test one channel's token
    python3 scripts/yt_upload.py --list-channels                           # which channel tokens are set

Note: until the Google Cloud project passes YouTube's API compliance audit, YouTube
locks every API upload to private, whatever --privacy says.
"""
import argparse
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
LOG = os.path.join(os.path.dirname(__file__), "..", "inside-impossible", "UPLOADS.md")


def token_var(channel):
    return "YT_REFRESH_TOKEN" + (f"_{channel.upper().replace('-', '_')}" if channel else "")


def creds(channel=None):
    tv = token_var(channel)
    missing = [k for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", tv) if not os.environ.get(k)]
    if missing:
        sys.exit(f"Missing environment variables: {', '.join(missing)}. Add them in the cloud environment settings.")
    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import Request

    c = Credentials(
        token=None,
        refresh_token=os.environ[tv],
        client_id=os.environ["YT_CLIENT_ID"],
        client_secret=os.environ["YT_CLIENT_SECRET"],
        token_uri="https://oauth2.googleapis.com/token",
        scopes=SCOPES,
    )
    try:
        c.refresh(Request())
    except Exception as e:  # invalid_grant = token revoked/expired (app left in "Testing" mode?)
        sys.exit(f"Could not refresh the YouTube token: {e}")
    return c


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
         "stream=width,height:format=duration", "-of", "json", path],
        capture_output=True, text=True, check=True,
    ).stdout
    j = json.loads(out)
    s = j["streams"][0]
    return int(s["width"]), int(s["height"]), float(j["format"]["duration"])


def validate(path, meta):
    errs = []
    w, h, dur = probe(path)
    if h <= w:
        errs.append(f"video is {w}x{h}; a Short must be vertical or square")
    if dur > 180:
        errs.append(f"video is {dur:.1f}s; Shorts must be 3 min or less")
    t = meta.get("title", "")
    if not t or len(t) > 100:
        errs.append(f"title must be 1-100 chars (got {len(t)})")
    if "<" in t or ">" in t:
        errs.append("title may not contain < or >")
    d = meta.get("description", "")
    if len(d) > 5000:
        errs.append(f"description over 5000 chars ({len(d)})")
    tags = meta.get("tags", [])
    if sum(len(x) + 2 for x in tags) > 500:
        errs.append("tags over 500 chars total")
    return errs, (w, h, dur)


def channel_name(c):
    """Channel title, if the token also has youtube.readonly; else None."""
    try:
        from googleapiclient.discovery import build
        r = build("youtube", "v3", credentials=c, cache_discovery=False).channels().list(part="snippet", mine=True).execute()
        return r["items"][0]["snippet"]["title"] if r.get("items") else None
    except Exception:
        return None


def upload(path, meta, privacy, publish_at, channel=None):
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload
    from googleapiclient.errors import HttpError

    yt = build("youtube", "v3", credentials=creds(channel), cache_discovery=False)
    status = {
        "privacyStatus": "private" if publish_at else privacy,
        "selfDeclaredMadeForKids": False,
        "containsSyntheticMedia": bool(meta.get("synthetic_media", False)),
    }
    if publish_at:
        status["publishAt"] = publish_at
    body = {
        "snippet": {
            "title": meta["title"],
            "description": meta.get("description", ""),
            "tags": meta.get("tags", []),
            "categoryId": str(meta.get("category_id", "28")),
            "defaultLanguage": "en",
            "defaultAudioLanguage": "en",
        },
        "status": status,
    }
    media = MediaFileUpload(path, mimetype="video/mp4", chunksize=8 * 1024 * 1024, resumable=True)
    req = yt.videos().insert(part="snippet,status", body=body, media_body=media)
    resp, tries = None, 0
    while resp is None:
        try:
            st, resp = req.next_chunk()
            if st:
                print(f"  uploaded {int(st.progress() * 100)}%")
        except HttpError as e:
            if e.resp.status in (500, 502, 503, 504) and tries < 5:
                tries += 1
                time.sleep(2 ** tries)
                continue
            sys.exit(f"Upload failed: {e}")
    return resp


def log(resp, path, meta, channel=None):
    vid = resp["id"]
    line = (f"| {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC | {channel or 'default'} | {meta['title']} | "
            f"https://youtube.com/shorts/{vid} | {resp['status']['privacyStatus']} | {os.path.basename(path)} |\n")
    new = not os.path.exists(LOG)
    with open(LOG, "a") as f:
        if new:
            f.write("# YouTube uploads\n\n| When | Channel | Title | Link | Privacy | File |\n|---|---|---|---|---|---|\n")
        f.write(line)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video", nargs="?")
    ap.add_argument("--meta", help="upload.json with title/description/tags")
    ap.add_argument("--privacy", default="private", choices=["private", "unlisted", "public"])
    ap.add_argument("--publish-at", help="RFC3339 UTC time, e.g. 2026-12-01T17:00:00Z (forces private until then)")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--check-auth", action="store_true")
    ap.add_argument("--channel", help="use YT_REFRESH_TOKEN_<CHANNEL> instead of YT_REFRESH_TOKEN")
    ap.add_argument("--list-channels", action="store_true", help="list which channel tokens are set (names only)")
    a = ap.parse_args()

    if a.list_channels:
        names = sorted(k for k in os.environ if k.startswith("YT_REFRESH_TOKEN"))
        for k in names:
            print(("default" if k == "YT_REFRESH_TOKEN" else k[len("YT_REFRESH_TOKEN_"):].lower()), f"({k})")
        if not names:
            print("No YT_REFRESH_TOKEN* variables set.")
        return
    if a.check_auth:
        c = creds(a.channel)
        name = channel_name(c)
        print(f"YouTube credentials OK for {a.channel or 'default'} (token refreshed)" + (f": channel \"{name}\"" if name else "."))
        return
    if not a.video or not a.meta:
        ap.error("video and --meta are required")
    meta = json.load(open(a.meta))
    errs, (w, h, dur) = validate(a.video, meta)
    print(f"{a.video}: {w}x{h}, {dur:.1f}s | title: {meta.get('title')!r}")
    if errs:
        sys.exit("Not uploading:\n  - " + "\n  - ".join(errs))
    if a.dry_run:
        print("Dry run OK: nothing uploaded.")
        return
    resp = upload(a.video, meta, a.privacy, a.publish_at, a.channel)
    log(resp, a.video, meta, a.channel)
    print(f"Uploaded: https://youtube.com/shorts/{resp['id']} ({resp['status']['privacyStatus']})")


if __name__ == "__main__":
    main()
