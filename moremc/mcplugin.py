"""Minecraft plugin jar handling."""

from __future__ import annotations

import zipfile
from pathlib import Path

PLUGIN_YMLS = ("plugin.yml", "paper-plugin.yml")


class McPluginJar:
    """A Minecraft plugin JAR file.

    Attributes:
        path: Path to the jar.
    """

    def __init__(self, path: Path | str) -> None:
        self.path = Path(path)

    def is_plugin(self) -> bool:
        """Return True if the jar contains a plugin.yml (or paper-plugin.yml)."""
        try:
            with zipfile.ZipFile(self.path) as zf:
                names = {n.lower() for n in zf.namelist()}
                return any(c in names for c in PLUGIN_YMLS)
        except (zipfile.BadZipFile, OSError):
            return False

    def read_meta(self) -> tuple[str | None, str | None, str]:
        """Return (name, version, yml_filename).

        :raises ValueError: if not a valid plugin jar.
        """
        try:
            with zipfile.ZipFile(self.path) as zf:
                names = {n.lower(): n for n in zf.namelist()}
                chosen = None
                for candidate in PLUGIN_YMLS:
                    if candidate in names:
                        chosen = names[candidate]
                        break
                if chosen is None:
                    raise ValueError("not a Minecraft plugin (no plugin.yml)")
                with zf.open(chosen) as fh:
                    text = fh.read().decode("utf-8", errors="replace")
                name, version = self._parse_plugin_yml(text)
                if not version:
                    raise ValueError(
                        f"not a Minecraft plugin ({chosen} has no version)"
                    )
                return name, version, chosen
        except zipfile.BadZipFile as e:
            raise ValueError("not a jar file") from e

    @staticmethod
    def _parse_plugin_yml(text: str) -> tuple[str | None, str | None]:
        """Return (name, version) from a top-level plugin.yml-style document."""
        name: str | None = None
        version: str | None = None
        for raw in text.splitlines():
            if not raw or raw[0].isspace():
                continue
            line = raw.split("#", 1)[0].strip()
            if not line or ":" not in line:
                continue
            key, _, val = line.partition(":")
            key = key.strip().lower()
            val = val.strip().strip("\"'")
            if not val:
                continue
            if key == "name" and name is None:
                name = val
            elif key == "version" and version is None:
                version = val
            if name and version:
                break
        return name, version
