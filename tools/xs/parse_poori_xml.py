#!/usr/bin/env python3
"""Complete Alight Motion XML parser for footage/deagzzz/preset_poori.xml.

Extracts every scene, embedded scene, media reference, bookmark, layer (text/shape/media/embedScene),
transform property & keyframe (with sorted normalized/relative/absolute times and easing curves),
fill/gradient/stroke/shadow styling, and every effect with ALL properties and keyframes.

Outputs:
  - analysis/deagzzz/preset/PRESET_DUMP.json
  - analysis/deagzzz/preset/PRESET_DUMP.md
"""
import json
import os
import sys
import xml.etree.ElementTree as ET
from collections import Counter


def parse_color_argb(val: str) -> dict:
    """Alight Motion stores colors as #AARRGGBB."""
    if not val or not val.startswith('#') or len(val) != 9:
        return {'raw': val}
    a = int(val[1:3], 16)
    r = int(val[3:5], 16)
    g = int(val[5:7], 16)
    b = int(val[7:9], 16)
    return {
        'raw': val,
        'hex_rgb': f'#{val[3:9]}',
        'rgba': f'rgba({r},{g},{b},{a / 255.0:.3f})',
        'a': a, 'r': r, 'g': g, 'b': b,
    }


def parse_kf_list(el, start_ms: int, end_ms: int):
    dur_ms = max(1, end_ms - start_ms)
    kfs = []
    for kf in el.findall('kf'):
        t_norm = float(kf.attrib['t'])
        rel_s = t_norm * dur_ms / 1000.0
        abs_s = (start_ms + t_norm * dur_ms) / 1000.0
        item = {
            't_norm': round(t_norm, 6),
            'rel_s': round(rel_s, 4),
            'abs_s': round(abs_s, 4),
            'v': kf.attrib.get('v', ''),
        }
        if 'e' in kf.attrib:
            item['e'] = kf.attrib['e']
        kfs.append(item)
    kfs.sort(key=lambda x: x['t_norm'])
    return kfs


def parse_anim_prop(el, start_ms: int, end_ms: int):
    """Parse an element that either has static attribute `value` or child `<kf>` elements."""
    if el is None:
        return None
    kfs = parse_kf_list(el, start_ms, end_ms)
    if kfs:
        return {'animated': True, 'keyframes': kfs}
    return {'animated': False, 'value': el.attrib.get('value', '')}


def parse_property(el, start_ms: int, end_ms: int):
    name = el.attrib.get('name', '')
    ptype = el.attrib.get('type', '')
    kfs = parse_kf_list(el, start_ms, end_ms)
    out = {'name': name, 'type': ptype}
    if kfs:
        out['animated'] = True
        out['keyframes'] = kfs
        if ptype == 'color':
            for k in out['keyframes']:
                k['color'] = parse_color_argb(k['v'])
    else:
        val = el.attrib.get('value', '')
        out['animated'] = False
        out['value'] = val
        if ptype == 'color':
            out['color'] = parse_color_argb(val)
    return out


def parse_effect(el, start_ms: int, end_ms: int):
    eid = el.attrib.get('id', '')
    short = eid.split('.')[-1]
    eff = {
        'id': eid,
        'short': short,
        'locallyApplied': el.attrib.get('locallyApplied', 'false') == 'true',
        'hidden': el.attrib.get('hidden', 'false') == 'true',
        'properties': {},
    }
    for prop in el.findall('property'):
        p = parse_property(prop, start_ms, end_ms)
        eff['properties'][p['name']] = p
    return eff


def parse_transform(el, start_ms: int, end_ms: int):
    if el is None:
        return {}
    tr = {}
    for child in el:
        tr[child.tag] = parse_anim_prop(child, start_ms, end_ms)
    return tr


def parse_stroke(el, start_ms: int, end_ms: int):
    if el is None:
        return None
    st = dict(el.attrib)
    color_el = el.find('color')
    if color_el is not None:
        st['color'] = parse_color_argb(color_el.attrib.get('value', ''))
    size_el = el.find('size')
    if size_el is not None:
        st['size'] = parse_anim_prop(size_el, start_ms, end_ms)
    for child in el:
        if child.tag not in ('color', 'size'):
            st[child.tag] = dict(child.attrib)
    return st


def parse_shadow(el, start_ms: int, end_ms: int):
    if el is None:
        return None
    sh = dict(el.attrib)
    for child in el:
        if child.tag == 'color':
            sh['color'] = parse_color_argb(child.attrib.get('value', ''))
        else:
            sh[child.tag] = parse_anim_prop(child, start_ms, end_ms)
    return sh


def parse_gradient(el):
    if el is None:
        return None
    g = dict(el.attrib)
    if 'startColor' in g:
        g['startColor_decoded'] = parse_color_argb(g['startColor'])
    if 'endColor' in g:
        g['endColor_decoded'] = parse_color_argb(g['endColor'])
    return g


def infer_layer_type(el, media_map):
    tag = el.tag
    if tag == 'text':
        return 'text'
    if tag == 'embedScene':
        return 'embedScene'
    if tag == 'nullobj':
        return 'nullobj'
    if tag == 'shape':
        if el.attrib.get('fillType') == 'media' or 'fillImage' in el.attrib:
            return 'media'
        return 'shape'
    return tag


def parse_layer(el, idx: int, media_map: dict, parent_offset_ms: int = 0):
    start_ms = int(el.attrib.get('startTime', '0'))
    end_ms = int(el.attrib.get('endTime', '0'))
    dur_ms = end_ms - start_ms
    ltype = infer_layer_type(el, media_map)
    label = el.attrib.get('label', '')

    content_el = el.find('content')
    text_content = content_el.text if content_el is not None and content_el.text is not None else None

    if not label:
        if ltype == 'text' and text_content:
            label = f'Text: {text_content.strip()[:40]}'
        elif ltype == 'media':
            uri = el.attrib.get('fillImage', '')
            m = media_map.get(uri, {})
            label = f"Media: {m.get('filename') or uri.split('/')[-1]}"
        else:
            label = f"{el.attrib.get('s', el.tag)} #{el.attrib.get('id', idx)}"

    layer = {
        'index': idx,
        'tag': el.tag,
        'type': ltype,
        'id': el.attrib.get('id', ''),
        'name': label,
        'start_ms': start_ms,
        'end_ms': end_ms,
        'dur_ms': dur_ms,
        'start_s': round(start_ms / 1000.0, 4),
        'end_s': round(end_ms / 1000.0, 4),
        'dur_s': round(dur_ms / 1000.0, 4),
        'parent_abs_start_s': round((parent_offset_ms + start_ms) / 1000.0, 4),
        'parent_abs_end_s': round((parent_offset_ms + end_ms) / 1000.0, 4),
        'attrib': dict(el.attrib),
        'transform': parse_transform(el.find('transform'), start_ms, end_ms),
    }

    if ltype == 'media':
        uri = el.attrib.get('fillImage', '')
        layer['media'] = media_map.get(uri, {'uri': uri})

    if ltype == 'text':
        layer['text'] = {
            'content': text_content,
            'font': el.attrib.get('font', ''),
            'size': float(el.attrib.get('size', '0')),
            'wrapWidth': int(el.attrib.get('wrapWidth', '0')),
            'align': el.attrib.get('align', ''),
        }

    fc = el.find('fillColor')
    if fc is not None:
        layer['fillColor'] = parse_color_argb(fc.attrib.get('value', ''))

    grad = parse_gradient(el.find('gradient'))
    if grad is not None:
        layer['gradient'] = grad

    stroke = parse_stroke(el.find('path-stroke'), start_ms, end_ms)
    if stroke is not None:
        layer['stroke'] = stroke

    shadow = parse_shadow(el.find('shadow'), start_ms, end_ms)
    if shadow is not None:
        layer['shadow'] = shadow

    border_el = el.find('border')
    if border_el is not None:
        layer['border'] = parse_shadow(border_el, start_ms, end_ms)

    if 'parent' in el.attrib:
        layer['parent'] = el.attrib['parent']

    # Shape-specific properties (e.g. rect size)
    extra_props = []
    for prop in el.findall('property'):
        extra_props.append(parse_property(prop, start_ms, end_ms))
    if extra_props:
        layer['shape_properties'] = extra_props

    # Effects
    effects = [parse_effect(ef, start_ms, end_ms) for ef in el.findall('effect')]
    layer['effects'] = effects

    # Extract text tracking convenience field
    if ltype == 'text':
        for ef in effects:
            if ef['short'] == 'textspacing':
                layer['text']['letterspacing'] = ef['properties'].get('letterspacing')
                layer['text']['linespacing'] = ef['properties'].get('linespacing')

    # Embedded scene children
    sub_scene = el.find('scene')
    if sub_scene is not None:
        layer['embedded_scene'] = parse_scene(sub_scene, media_map, parent_offset_ms + start_ms)

    return layer


def parse_scene(scene_el, media_map: dict, parent_offset_ms: int = 0):
    local_media = dict(media_map)
    media_list = []
    for m in scene_el.findall('media'):
        d = dict(m.attrib)
        media_list.append(d)
        if 'uri' in d:
            local_media[d['uri']] = d

    bookmarks = [int(b.attrib['t']) for b in scene_el.findall('bookmark')]
    layers = []
    idx = 0
    for child in scene_el:
        if child.tag in ('shape', 'text', 'embedScene', 'nullobj'):
            layers.append(parse_layer(child, idx, local_media, parent_offset_ms))
            idx += 1

    return {
        'title': scene_el.attrib.get('title', '').strip(),
        'width': int(scene_el.attrib.get('width', '0')),
        'height': int(scene_el.attrib.get('height', '0')),
        'fps': int(scene_el.attrib.get('fps', '60')),
        'totalTime_ms': int(scene_el.attrib.get('totalTime', '0')),
        'totalTime_s': round(int(scene_el.attrib.get('totalTime', '0')) / 1000.0, 4),
        'bgcolor': parse_color_argb(scene_el.attrib.get('bgcolor', '#ff000000')),
        'am': scene_el.attrib.get('am', ''),
        'bookmarks_ms': bookmarks,
        'media': media_list,
        'layers': layers,
    }


def collect_stats(scene_data):
    effect_counts = Counter()
    kf_count = 0
    layer_types = Counter()
    fonts = Counter()

    def walk_layers(layers):
        nonlocal kf_count
        for L in layers:
            layer_types[L['type']] += 1
            if L['type'] == 'text':
                fonts[L['text']['font']] += 1
            for k, v in L['transform'].items():
                if v and v.get('animated'):
                    kf_count += len(v['keyframes'])
            if L.get('stroke') and isinstance(L['stroke'].get('size'), dict) and L['stroke']['size'].get('animated'):
                kf_count += len(L['stroke']['size']['keyframes'])
            for ef in L['effects']:
                effect_counts[ef['short']] += 1
                for p in ef['properties'].values():
                    if p.get('animated'):
                        kf_count += len(p['keyframes'])
            if 'embedded_scene' in L:
                walk_layers(L['embedded_scene']['layers'])

    walk_layers(scene_data['layers'])
    return {
        'total_layers': sum(layer_types.values()),
        'layer_types': dict(layer_types),
        'total_effects': sum(effect_counts.values()),
        'effect_counts': dict(effect_counts.most_common()),
        'total_keyframes': kf_count,
        'fonts': dict(fonts),
    }


def fmt_anim(prop):
    if prop is None:
        return 'none'
    if not prop.get('animated'):
        v = prop.get('value', '')
        if 'color' in prop and 'hex_rgb' in prop['color']:
            return f"`{v}` ({prop['color']['rgba']})"
        return f"`{v}`"
    parts = []
    for k in prop['keyframes']:
        e_str = f" ease=`{k['e']}`" if 'e' in k else ''
        c_str = f" ({k['color']['rgba']})" if 'color' in k and 'rgba' in k['color'] else ''
        parts.append(f"[t={k['t_norm']:.4f} / +{k['rel_s']:.3f}s / @{k['abs_s']:.3f}s -> `{k['v']}`{c_str}{e_str}]")
    return ' -> '.join(parts)


def render_layer_md(L, prefix=''):
    lines = []
    hid = L['id']
    blend = L['attrib'].get('blending', 'normal')
    speed = L['attrib'].get('speed')
    extra_meta = []
    if blend != 'normal':
        extra_meta.append(f"blend=`{blend}`")
    if speed:
        extra_meta.append(f"speed=`{speed}`")
    if L['attrib'].get('s'):
        extra_meta.append(f"shape=`{L['attrib']['s']}`")
    if L['attrib'].get('fillType'):
        extra_meta.append(f"fillType=`{L['attrib']['fillType']}`")
    if L.get('parent'):
        extra_meta.append(f"parent=`{L['parent']}`")
    meta_s = (' | ' + ', '.join(extra_meta)) if extra_meta else ''

    lines.append(
        f"### {prefix}Layer {L['index']}: `{L['name']}` ({L['type']}, id=`{hid}`)\n"
    )
    time_line = f"- **Time:** `{L['start_s']:.3f}s – {L['end_s']:.3f}s` (dur `{L['dur_s']:.3f}s`, ms `{L['start_ms']}–{L['end_ms']}`)"
    if prefix:
        time_line += f" | **Parent abs:** `{L['parent_abs_start_s']:.3f}s – {L['parent_abs_end_s']:.3f}s`"
    time_line += meta_s
    lines.append(time_line)

    if L['type'] == 'media':
        m = L.get('media', {})
        lines.append(f"- **Media:** `{m.get('filename', m.get('uri', ''))}` ({m.get('width', '?')}×{m.get('height', '?')}, type=`{m.get('type', '?')}`)")

    if L['type'] == 'text':
        tx = L['text']
        lines.append(
            f"- **Text:** `\"{tx['content']}\"` | font=`{tx['font']}` | size=`{tx['size']}` | align=`{tx['align']}` | wrapWidth=`{tx['wrapWidth']}`"
        )
        if 'letterspacing' in tx or 'linespacing' in tx:
            lines.append(
                f"  - tracking: letterspacing={fmt_anim(tx.get('letterspacing'))}, linespacing={fmt_anim(tx.get('linespacing'))}"
            )

    if 'fillColor' in L:
        fc = L['fillColor']
        lines.append(f"- **Fill Color:** `{fc.get('raw')}` ({fc.get('rgba', '')})")
    if 'gradient' in L:
        g = L['gradient']
        lines.append(
            f"- **Fill Gradient:** type=`{g.get('type')}` start=`{g.get('start')}` `{g.get('startColor')}` ({g.get('startColor_decoded', {}).get('rgba', '')}) -> end=`{g.get('end')}` `{g.get('endColor')}` ({g.get('endColor_decoded', {}).get('rgba', '')})"
        )
    if 'stroke' in L:
        st = L['stroke']
        c = st.get('color', {})
        lines.append(
            f"- **Stroke (`path-stroke`):** enabled=`{st.get('enabled', 'true')}`, dir=`{st.get('direction')}`, cap=`{st.get('cap')}`, join=`{st.get('join')}`, end-size=`{st.get('end-size')}`, color=`{c.get('raw')}` ({c.get('rgba', '')}), size={fmt_anim(st.get('size'))}"
        )
    if 'shadow' in L:
        sh = L['shadow']
        c = sh.get('color', {})
        lines.append(
            f"- **Layer Shadow:** enabled=`{sh.get('enabled', 'true')}`, dir=`{sh.get('direction')}`, color=`{c.get('raw')}` ({c.get('rgba', '')}), size={fmt_anim(sh.get('size'))}, offset={fmt_anim(sh.get('offset'))}"
        )
    if 'border' in L:
        bd = L['border']
        c = bd.get('color', {})
        lines.append(
            f"- **Border:** enabled=`{bd.get('enabled', 'true')}`, dir=`{bd.get('direction')}`, color=`{c.get('raw')}` ({c.get('rgba', '')}), size={fmt_anim(bd.get('size'))}"
        )
    if 'shape_properties' in L:
        sp = ', '.join(f"{p['name']}({p['type']})={fmt_anim(p)}" for p in L['shape_properties'])
        lines.append(f"- **Shape Properties:** {sp}")

    # Transform
    if L['transform']:
        lines.append("- **Transform:**")
        for tk, tv in L['transform'].items():
            lines.append(f"  - `{tk}`: {fmt_anim(tv)}")

    # Effects
    if L['effects']:
        lines.append(f"- **Effects ({len(L['effects'])}):**")
        for ei, ef in enumerate(L['effects']):
            hid_tag = ' **[HIDDEN]**' if ef['hidden'] else ''
            loc_tag = ' (local)' if ef['locallyApplied'] else ''
            lines.append(f"  {ei + 1}. **`{ef['short']}`** (`{ef['id']}`){loc_tag}{hid_tag}")
            for pn, pv in ef['properties'].items():
                lines.append(f"     - `{pn}` ({pv['type']}): {fmt_anim(pv)}")
    else:
        lines.append("- **Effects:** none")

    # Embedded scene
    if 'embedded_scene' in L:
        es = L['embedded_scene']
        lines.append(
            f"\n#### {prefix}Embedded Scene inside `{L['name']}` (`{es['width']}×{es['height']}`, `{es['fps']} fps`, dur `{es['totalTime_s']:.3f}s`, {len(es['layers'])} child layers)\n"
        )
        for child in es['layers']:
            lines.extend(render_layer_md(child, prefix=prefix + f"[{L['name']}] "))

    lines.append("")
    return lines


def main():
    xml_path = sys.argv[1] if len(sys.argv) > 1 else 'footage/deagzzz/preset_poori.xml'
    out_dir = sys.argv[2] if len(sys.argv) > 2 else 'analysis/deagzzz/preset'
    base_name = sys.argv[3] if len(sys.argv) > 3 else 'PRESET_DUMP'

    tree = ET.parse(xml_path)
    root = tree.getroot()
    scene = parse_scene(root, {})
    stats = collect_stats(scene)

    os.makedirs(out_dir, exist_ok=True)

    payload = {'source': xml_path, 'stats': stats, 'scene': scene}
    json_path = os.path.join(out_dir, f'{base_name}.json')
    with open(json_path, 'w') as f:
        json.dump(payload, f, indent=2)

    md = []
    md.append(f"# Alight Motion Preset Dump: `{scene['title']}`\n")
    md.append(f"- **Source XML:** `{xml_path}` (gitignored; do not commit XML)")
    md.append(f"- **Canvas:** `{scene['width']}×{scene['height']}` @ `{scene['fps']} fps` | **Duration:** `{scene['totalTime_s']:.3f}s` (`{scene['totalTime_ms']} ms`) | **BG:** `{scene['bgcolor']['raw']}`")
    md.append(f"- **Alight Motion Version:** `{scene['am']}`")
    md.append(f"- **Bookmarks (ms):** `{scene['bookmarks_ms']}`")
    md.append(f"- **Totals:** `{stats['total_layers']}` layers (`{stats['layer_types']}`), `{stats['total_effects']}` effects, `{stats['total_keyframes']}` keyframes")
    md.append(f"- **Fonts:** `{stats['fonts']}`\n")

    md.append("## Effect Counts\n")
    md.append("| Effect (`short`) | Count |")
    md.append("|---|---:|")
    for k, v in stats['effect_counts'].items():
        md.append(f"| `{k}` | {v} |")
    md.append("")

    md.append("## Media References\n")
    for m in scene['media']:
        md.append(f"- `{m.get('uri')}` -> `{m.get('filename', '(unnamed)')}` (`{m.get('width')}×{m.get('height')}`, `{m.get('type')}`)")
    md.append("")

    md.append("## Timeline Overview (Sorted by Start Time)\n")
    md.append("| # | Start | End | Dur | Type | Name | Effects |")
    md.append("|---:|---:|---:|---:|---|---|---|")
    for L in sorted(scene['layers'], key=lambda x: (x['start_ms'], x['index'])):
        efs = ', '.join(ef['short'] + ('(hidden)' if ef['hidden'] else '') for ef in L['effects'])
        md.append(f"| {L['index']} | {L['start_s']:.3f}s | {L['end_s']:.3f}s | {L['dur_s']:.3f}s | {L['type']} | `{L['name']}` | {efs} |")
    md.append("")

    md.append("## Full Layer & Effect Dump (XML Stacking Order: Bottom to Top)\n")
    for L in scene['layers']:
        md.extend(render_layer_md(L))

    md_path = os.path.join(out_dir, f'{base_name}.md')
    with open(md_path, 'w') as f:
        f.write('\n'.join(md))

    print(f"Wrote {json_path} and {md_path}")
    print("Stats:", json.dumps(stats, indent=2))


if __name__ == '__main__':
    main()
