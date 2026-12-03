"""Build manifest.json for the launcher.

Usage:  python build_manifest.py <content_dir> [--base-url https://host/path/] [--strict mods]

<content_dir> mirrors the game folder: content_dir/mods/*.jar, content_dir/config/*.toml, ...
Upload the whole <content_dir> (with the generated manifest.json at its root) to any static host
(nginx, GitHub Pages / raw, S3, plain `python -m http.server`).
Add `.once` marker: files listed in --once (glob) are only installed if missing (e.g. options.txt).
"""
import argparse
import fnmatch
import hashlib
import json
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("content_dir")
    ap.add_argument("--base-url", default="", help="optional; default = manifest's own directory")
    ap.add_argument("--strict", nargs="*", default=[], help="dirs where files NOT on the host are deleted on clients (default: none, players keep their own mods)")
    ap.add_argument("--once", nargs="*", default=[], help="glob patterns of files installed only if missing")
    ap.add_argument("--server", default="", help="Minecraft server address, optionally with port")
    ap.add_argument("--server-name", default="", help="Minecraft server display name")
    a = ap.parse_args()

    root = Path(a.content_dir).resolve()
    files = []
    for f in sorted(root.rglob("*")):
        if not f.is_file() or f.name == "manifest.json":
            continue
        rel = f.relative_to(root).as_posix()
        h = hashlib.sha256(f.read_bytes()).hexdigest()
        e = {"path": rel, "size": f.stat().st_size, "sha256": h}
        if any(fnmatch.fnmatch(rel, p) for p in a.once):
            e["mode"] = "once"
        files.append(e)
    manifest = {"version": 1, "strict_dirs": a.strict, "files": files}
    if a.server:
        manifest["server"] = {"address": a.server, "name": a.server_name or a.server}
    if a.base_url:
        manifest["base_url"] = a.base_url if a.base_url.endswith("/") else a.base_url + "/"
    (root / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"manifest.json: {len(files)} files")


if __name__ == "__main__":
    main()
