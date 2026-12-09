"""Search helpers for modpack files and JARs."""

from __future__ import annotations

import os
import zipfile
from pathlib import Path
from typing import Iterable

TEXT_EXTS = {
    ".json", ".toml", ".cfg", ".yml", ".yaml", ".txt", ".md", ".js", ".zs", ".mcmeta",
}
SKIP_DIRS = {".git", "__pycache__", "libraries", "logs", "versions"}


def is_text_file(path: Path) -> bool:
    """Return True if the path looks like a text file we should search."""
    return path.suffix.lower() in TEXT_EXTS or path.suffix == ""


def search_text_tree(
    root: Path,
    terms: Iterable[str],
    max_hits: int = 100,
) -> list[str]:
    """Walk a directory tree and return matching lines.

    :param root: Directory to search.
    :param terms: Search terms (case-insensitive).
    :param max_hits: Stop after this many hits.
    :return: List of ``path:line: content`` strings.
    """
    hits: list[str] = []
    if not root.exists():
        return hits
    terms_lower = [t.lower() for t in terms]
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            path = Path(dirpath) / name
            if not is_text_file(path):
                continue
            try:
                text = path.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            lower = text.lower()
            for term in terms_lower:
                if term in lower:
                    for i, line in enumerate(text.splitlines()):
                        if term in line.lower():
                            hits.append(f"{path}:{i + 1}: {line.strip()[:200]}")
                            if len(hits) >= max_hits:
                                return hits
                    break
    return hits


def search_jars(
    mods_dir: Path,
    terms: Iterable[str],
    max_hits: int = 100,
    name_filter: str | None = None,
) -> list[str]:
    """Search text entries inside JAR files.

    :param mods_dir: Directory containing .jar files.
    :param terms: Search terms (case-insensitive).
    :param max_hits: Stop after this many hits.
    :param name_filter: Only search JARs whose name contains this (case-insensitive).
    :return: List of ``jar::entry:line: content`` strings.
    """
    hits: list[str] = []
    if not mods_dir.exists():
        return hits
    terms_lower = [t.lower() for t in terms]
    for jar in sorted(mods_dir.glob("*.jar")):
        if name_filter and name_filter.lower() not in jar.name.lower():
            continue
        try:
            with zipfile.ZipFile(jar) as zf:
                for info in zf.infolist():
                    if info.is_dir():
                        continue
                    name_lower = info.filename.lower()
                    if not any(name_lower.endswith(ext) for ext in TEXT_EXTS):
                        continue
                    try:
                        data = zf.read(info).decode("utf-8", errors="ignore")
                    except (OSError, UnicodeError):
                        continue
                    lower = data.lower()
                    for term in terms_lower:
                        if term in lower:
                            for i, line in enumerate(data.splitlines()):
                                if term in line.lower():
                                    hits.append(
                                        f"{jar.name}::{info.filename}:{i + 1}: "
                                        f"{line.strip()[:200]}"
                                    )
                                    if len(hits) >= max_hits:
                                        return hits
                            break
        except zipfile.BadZipFile:
            continue
        except OSError as e:
            print(f"Warning: {jar.name}: {e}")
    return hits


def search_modpack(
    root: Path,
    terms: Iterable[str],
    *,
    search_jars: bool = False,
    jar_filter: str | None = None,
    max_hits: int = 100,
) -> tuple[list[str], list[str]]:
    """Search common modpack locations for terms.

    :param root: Server root (contains config/, mods/, etc.).
    :param terms: Search terms.
    :param search_jars: Also search inside mods/*.jar.
    :param jar_filter: Optional JAR name filter.
    :param max_hits: Max hits per phase.
    :return: (text_hits, jar_hits).
    """
    text_roots = [
        root / "config",
        root / "defaultconfigs",
        root / "moddata",
        root / "kubejs",
        root / "datapacks",
        root / "world" / "datapacks",
    ]
    all_text: list[str] = []
    for tr in text_roots:
        if tr.exists():
            hits = search_text_tree(tr, terms, max_hits)
            all_text.extend(hits)
            if len(all_text) >= max_hits:
                break

    jar_hits: list[str] = []
    if search_jars:
        jar_hits = search_jars(root / "mods", terms, max_hits, jar_filter)

    return all_text[:max_hits], jar_hits[:max_hits]
