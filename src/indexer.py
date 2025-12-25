import os
from typing import Dict, Any, List

def index_repo(path: str) -> Dict[str, Any]:
    info = {
        "root": os.path.abspath(path),
        "files": [],
        "important_paths": {},
        "package_info": {},
    }

    for root, dirs, files in os.walk(path):
        for fn in files:
            fp = os.path.join(root, fn)
            rel = os.path.relpath(fp, path)
            _, ext = os.path.splitext(fn)
            info["files"].append({"path": rel, "size": os.path.getsize(fp), "ext": ext})

    # detect important dirs
    for name in ("src", "tests", "examples", "notebooks", "docs"):
        p = os.path.join(path, name)
        if os.path.exists(p):
            info["important_paths"][name] = p

    # minimal pyproject/setup detection
    pyproj = os.path.join(path, "pyproject.toml")
    setup_py = os.path.join(path, "setup.py")
    if os.path.exists(pyproj):
        try:
            import tomllib as _tl  # py3.11+
            with open(pyproj, "rb") as f:
                data = _tl.load(f)
            info["package_info"]["pyproject"] = data
        except Exception:
            try:
                import toml as _t
                data = _t.load(pyproj)
                info["package_info"]["pyproject"] = data
            except Exception:
                info["package_info"]["pyproject"] = None
    elif os.path.exists(setup_py):
        info["package_info"]["setup.py"] = True

    return info
