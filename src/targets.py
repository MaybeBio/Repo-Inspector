import os
from typing import List, Dict, Any

def detect_dynamic_targets(repo_root: str, index_info: Dict[str, Any], ast_summaries: List[str]) -> List[Dict[str, str]]:
    targets = []
    seen = set()

    # package name from pyproject
    pkg = None
    proj = index_info.get('package_info', {}).get('pyproject')
    if proj:
        # try common locations
        for k in ('project', 'tool', 'tool.poetry'):
            pass
        # naive: look for [project][name] or [tool.poetry][name]
        try:
            if 'project' in proj and 'name' in proj['project']:
                pkg = proj['project']['name']
            elif 'tool' in proj and 'poetry' in proj['tool'] and 'name' in proj['tool']['poetry']:
                pkg = proj['tool']['poetry']['name']
        except Exception:
            pkg = None

    if pkg:
        targets.append({"target": pkg, "hint": "module"})
        seen.add(pkg)

    # from summaries: look for files with __main__
    for md in ast_summaries:
        try:
            with open(md, 'r', encoding='utf-8') as f:
                txt = f.read()
        except Exception:
            continue
        if 'Has __main__: True' in txt or 'typer' in txt or 'click' in txt or 'argparse' in txt:
            # derive original path
            base = os.path.basename(md).rsplit('.md',1)[0]
            rel = base.replace('__', os.path.sep)
            fp = os.path.join(repo_root, rel)
            if os.path.exists(fp) and fp.endswith('.py'):
                if fp not in seen:
                    targets.append({"target": fp, "hint": "file"})
                    seen.add(fp)

    # fallback: look for top-level scripts in repo root
    for candidate in ('run.py', 'main.py', 'cli.py'):
        p = os.path.join(repo_root, candidate)
        if os.path.exists(p) and p not in seen:
            targets.append({"target": p, "hint": "file"})
            seen.add(p)

    return targets
