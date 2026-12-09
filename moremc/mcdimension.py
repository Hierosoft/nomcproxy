"""Minecraft dimension representation."""

from __future__ import annotations

from pathlib import Path


class McDimension:
    """One dimension of a world (overworld, nether, end, or modded DIM*).

    Attributes:
        dim_dir: Absolute path to the dimension folder.
        name: Human-readable dimension name.
    """

    def __init__(self, dim_dir: Path, name: str) -> None:
        self.dim_dir = dim_dir.resolve()
        self.name = name

    def __repr__(self) -> str:
        return f"McDimension({self.name!r}, {self.dim_dir})"
