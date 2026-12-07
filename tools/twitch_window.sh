#!/bin/bash
# Download a time window of a Twitch VOD (also while the stream is still live) straight from its fMP4 HLS playlist:
# init segment + the 10 s segments covering [start, end], concatenated, then trimmed with -c copy.
# ffmpeg -ss on Twitch's EVENT playlists walks every segment from the start, so this fetches only what is needed.
# Usage: tools/twitch_window.sh <vod_id> <format: Audio_Only|1080p60|720p60|...> <start_s> <end_s> <out.mp4>
set -e
VOD=$1 FMT=$2 A=$3 B=$4 OUT=$5
U=$(yt-dlp -g -f "$FMT" "https://www.twitch.tv/videos/$VOD" 2>/dev/null); BASE=${U%/*}
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
curl -s --retry 4 "$U" > "$TMP/pl.m3u8"
SEG=$(grep -m1 EXT-X-TARGETDURATION "$TMP/pl.m3u8" | cut -d: -f2)
INIT=$(grep -m1 -o 'URI="[^"]*"' "$TMP/pl.m3u8" | cut -d'"' -f2)
s0=$(python3 -c "print(int($A//$SEG))"); s1=$(python3 -c "print(int($B//$SEG))")
curl -s --retry 4 -o "$TMP/init.mp4" "$BASE/$INIT"
seq $s0 $s1 | xargs -P 8 -I{} curl -s --retry 4 -o "$TMP/{}.mp4" "$BASE/{}.mp4"
for i in $(seq $s0 $s1); do [ -s "$TMP/$i.mp4" ] || curl -s --retry 4 -o "$TMP/$i.mp4" "$BASE/$i.mp4"; done
(cat "$TMP/init.mp4"; for i in $(seq $s0 $s1); do cat "$TMP/$i.mp4"; done) > "$TMP/cat.mp4"
off=$(python3 -c "print($A - $s0*$SEG)")
ffmpeg -v error -y -ss "$off" -i "$TMP/cat.mp4" -t "$(python3 -c "print($B-$A)")" -c copy -avoid_negative_ts make_zero "$OUT"
echo "$OUT $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT")"
