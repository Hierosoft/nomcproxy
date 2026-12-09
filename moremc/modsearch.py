#!/usr/bin/env python3
"""Search Tekxit 4 (or other) modpack files for terms.

Usage (from the server root or anywhere):
  python3 search-modpack.py --root /var/lib/pterodactyl/volumes/<id> --term manganese --term steel

By default it searches text files under config/, defaultconfigs/, moddata/,
kubejs/, and any datapacks/ folder, then optionally opens JARs in mods/
and searches inside them for the same terms.

It does not extract JARs permanently; it reads zip entries in memory.
"""

import argparse
import os
import sys
import zipfile
from pathlib import Path


TEXT_EXTS = {".json", ".toml", ".cfg", ".yml", ".yaml", ".txt", ".md", ".js", ".zs", ".mcmeta"}
SKIP_DIRS = {".git", "__pycache__", "libraries", "logs", "versions"}


def is_text_file(path: Path) -> bool:
    return path.suffix.lower() in TEXT_EXTS or path.suffix == ""


def search_text_tree(root: Path, terms: list[str], max_hits: int) -> list[str]:
    hits = []
    if not root.exists():
        return hits
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            path = Path(dirpath) / name
            if not is_text_file(path):
                continue
            try:
                text = path.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            lower = text.lower()
            for term in terms:
                if term.lower() in lower:
                    # collect a short context line
                    for i, line in enumerate(text.splitlines()):
                        if term.lower() in line.lower():
                            hits.append(f"{path}:{i+1}: {line.strip()[:200]}")
                            if len(hits) >= max_hits:
                                return hits
                    break
    return hits


def search_jars(mods_dir: Path, terms: list[str], max_hits: int, name_filter: str | None) -> list[str]:
    hits = []
    if not mods_dir.exists():
        return hits
    for jar in sorted(mods_dir.glob("*.jar")):
        if name_filter and name_filter.lower() not in jar.name.lower():
            continue
        try:
            with zipfile.ZipFile(jar) as zf:
                for info in zf.infolist():
                    if info.is_dir():
                        continue
                    # only text-ish entries
                    name_lower = info.filename.lower()
                    if not any(name_lower.endswith(ext) for ext in TEXT_EXTS) and not name_lower.endswith(".json"):
                        continue
                    try:
                        data = zf.read(info).decode("utf-8", errors="ignore")
                    except Exception:
                        continue
                    lower = data.lower()
                    for term in terms:
                        if term.lower() in lower:
                            for i, line in enumerate(data.splitlines()):
                                if term.lower() in line.lower():
                                    hits.append(f"{jar.name}::{info.filename}:{i+1}: {line.strip()[:200]}")
                                    if len(hits) >= max_hits:
                                        return hits
                            break
        except zipfile.BadZipFile:
            continue
        except Exception as e:
            print(f"Warning: {jar.name}: {e}", file=sys.stderr)
    return hits


def main() -> int:
    p = argparse.ArgumentParser(description="Search modpack configs and JARs for terms.")
    p.add_argument("--root", type=Path, default=Path("."), help="Server root (contains mods/, config/, etc.)")
    p.add_argument("--term", action="append", required=True, help="Term to search (repeatable)")
    p.add_argument("--jars", action="store_true", help="Also search inside mods/*.jar")
    p.add_argument("--jar-filter", default=None, help="Only search JARs whose name contains this (case-insensitive)")
    p.add_argument("--max", type=int, default=100, help="Max hits per phase")
    args = p.parse_args()

    root = args.root.resolve()
    terms = args.term

    print(f"Searching under {root} for: {', '.join(terms)}\n")

    text_roots = [
        root / "config",
        root / "defaultconfigs",
        root / "moddata",
        root / "kubejs",
        root / "datapacks",
        root / "world" / "datapacks",
    ]
    all_text = []
    for tr in text_roots:
        if tr.exists():
            print(f"Text search: {tr}")
            hits = search_text_tree(tr, terms, args.max)
            all_text.extend(hits)
            if len(all_text) >= args.max:
                break

    if all_text:
        print("\n--- Text hits ---")
        for h in all_text[: args.max]:
            print(h)
    else:
        print("No text hits in config/datapack locations.")

    if args.jars:
        print("\n--- JAR search ---")
        jar_hits = search_jars(root / "mods", terms, args.max, args.jar_filter)
        if jar_hits:
            for h in jar_hits[: args.max]:
                print(h)
        else:
            print("No JAR hits.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
