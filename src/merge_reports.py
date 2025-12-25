import os
import hashlib
import re
from typing import List, Tuple

def _safe(s: str) -> str:
    s = s.replace(os.sep, '_')
    s = re.sub(r'[^0-9A-Za-z_.-]', '_', s)
    s = re.sub(r'__+', '_', s)
    return s.strip('_')[:120]

def collect_md_reports(dyn_dir: str) -> List[str]:
    if not os.path.exists(dyn_dir):
        return []
    files = [os.path.join(dyn_dir, f) for f in os.listdir(dyn_dir) if f.endswith('.md')]
    files.sort()
    return files

def _short_title(md_text: str) -> str:
    # Prefer header lines like '# Documentation for `X`' or first level-1 header
    for line in md_text.splitlines():
        s = line.strip()
        if s.startswith('#'):
            return s.lstrip('#').strip()
    # fallback first non-empty line
    for line in md_text.splitlines():
        if line.strip():
            return line.strip()[:80]
    return 'Report'

def merge_dynamic_reports(dyn_dir: str, out_name: str = 'merged_dynamic.md') -> Tuple[str, List[str]]:
    files = collect_md_reports(dyn_dir)
    if not files:
        return ('', [])

    seen_hashes = set()
    included = []
    parts = []
    title_map = {}

    for fp in files:
        try:
            with open(fp, 'r', encoding='utf-8') as f:
                txt = f.read()
        except Exception:
            continue
        norm = txt.replace('\r\n', '\n').strip()
        h = hashlib.sha256(norm.encode('utf-8')).hexdigest()
        if h in seen_hashes:
            continue
        seen_hashes.add(h)
        title = _short_title(norm)
        rel = os.path.basename(fp)
        entry = {'path': rel, 'title': title, 'content': norm}
        # group by title to merge reports about the same logical module
        if title in title_map:
            title_map[title].append(entry)
        else:
            title_map[title] = [entry]
        included.append(fp)

    # flatten grouped parts in stable order
    for title, group in title_map.items():
        parts.append({'title': title, 'group': group})

    if not parts:
        return ('', [])

    out_path = os.path.join(dyn_dir, out_name)
    with open(out_path, 'w', encoding='utf-8') as out:
        out.write('# Merged Dynamic Analysis Reports\n\n')
        out.write('This document aggregates dynamic analysis outputs and removes exact-duplicate reports.\n\n')
        out.write('## Table of contents\n')
        for i, p in enumerate(parts, start=1):
            anchor = _safe(p['title']) or f'section_{i}'
            # list all source files for this titled section
            srcs = ', '.join([g['path'] for g in p.get('group', [])])
            out.write(f"- [{p['title']}](#{anchor}) — {srcs}\n")
        out.write('\n---\n')

        for i, p in enumerate(parts, start=1):
            anchor = _safe(p['title']) or f'section_{i}'
            out.write(f"\n## {p['title']}\n")
            # list sources
            out.write('\n**Sources:**\n')
            for g in p.get('group', []):
                out.write(f"- {g['path']}\n")
            out.write('\n')
            # include each group's content separated
            for g in p.get('group', []):
                out.write(f"<!-- source: {g['path']} -->\n\n")
                out.write(g['content'])
                out.write('\n\n---\n')

    return (out_path, included)
