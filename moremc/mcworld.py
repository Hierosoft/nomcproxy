"""Minecraft world folder and its dimensions."""

from __future__ import annotations

import re
from pathlib import Path
from typing import List

from moremc.mcdimension import McDimension

# UUID player-data filename pattern (post-1.7.6)
UUID_DAT_RE = re.compile(
    r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\.dat$",
    re.IGNORECASE,
)


class McWorld:
    """A Minecraft world folder and its dimensions.

    Attributes:
        world_dir: Absolute path to the world root.
        dimensions: Discovered dimensions (overworld, nether, end, modded).
    """

    def __init__(self, world_dir: Path) -> None:
        self.world_dir = world_dir.resolve()
        self.dimensions: List[McDimension] = []
        self._discover_dimensions()

    def _discover_dimensions(self) -> None:
        if not self.world_dir.is_dir():
            return
        # Overworld is the world root itself
        self.dimensions.append(McDimension(self.world_dir, "overworld"))
        # Standard dimensions
        for dim_name, folder in (("nether", "DIM-1"), ("end", "DIM1")):
            dim_path = self.world_dir / folder
            if dim_path.is_dir():
                self.dimensions.append(McDimension(dim_path, dim_name))
        # Additional / modded dimensions
        for child in self.world_dir.iterdir():
            if (
                child.is_dir()
                and child.name.startswith("DIM")
                and child.name not in ("DIM-1", "DIM1")
            ):
                self.dimensions.append(McDimension(child, child.name))

    def player_data_path(self, username: str) -> Path:
        """Classic pre-UUID player data location.

        :param username: Player username.
        :return: Path to ``players/<username>.dat``.
        """
        return self.world_dir / "players" / f"{username}.dat"

    def uses_uuids(self) -> bool:
        """Return True if this world stores player data by UUID."""
        candidates = []
        for folder_name in ("players", "playerdata"):
            folder = self.world_dir / folder_name
            if folder.is_dir():
                candidates.extend(folder.iterdir())
        return any(UUID_DAT_RE.match(p.name) for p in candidates if p.is_file())

    def __repr__(self) -> str:
        return f"McWorld({self.world_dir})"
