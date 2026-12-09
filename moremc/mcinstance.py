"""Minecraft server instance (base folder containing server.properties)."""

from __future__ import annotations

import re
import shutil
import sqlite3
from pathlib import Path
from typing import List, Set

from moremc.mcworld import McWorld

try:
    import nbtlib
    HAS_NBTLIB = True
except ImportError:
    nbtlib = None  # type: ignore
    HAS_NBTLIB = False

# Extensions handled by simple text replacement (no parsing modules)
TEXT_EXTENSIONS = {".ini", ".conf", ".json", ".yml", ".yaml", ".toml"}

# SQLite extensions (attempt open; fail-soft if not actually SQLite)
SQLITE_EXTENSIONS = {".db", ".sqlite", ".sqlite3"}

BACKUP_SUFFIX = ".rename-mc-user.bak"


class McInstance:
    """A Minecraft server instance (base folder containing server.properties).

    Attributes:
        base_dir: Absolute path to the server root.
        server_properties: Path to server.properties.
        world_name: Value of level-name.
        world: Corresponding McWorld.
    """

    def __init__(self, base_dir: Path | str) -> None:
        self.base_dir = Path(base_dir).resolve()
        self.server_properties = self.base_dir / "server.properties"
        if not self.server_properties.is_file():
            raise FileNotFoundError(
                f"server.properties not found in {self.base_dir}. "
                "This must be the Minecraft server base folder."
            )
        self.world_name = self._read_level_name()
        self.world = McWorld(self.base_dir / self.world_name)

    def _read_level_name(self) -> str:
        for line in self.server_properties.read_text(
            encoding="utf-8", errors="replace"
        ).splitlines():
            line = line.strip()
            if line.startswith("level-name="):
                name = line.split("=", 1)[1].strip()
                if name:
                    return name
        raise ValueError("level-name not found in server.properties")

    def rename_user(
        self,
        old_name: str,
        new_name: str,
        *,
        force: bool = False,
        dry_run: bool = False,
        remove_locks: bool = False,
    ) -> None:
        """Rename a username across server files.

        :param old_name: Current username.
        :param new_name: Replacement username.
        :param force: Continue if player data file is missing.
        :param dry_run: Report changes without writing.
        :param remove_locks: Delete known lock files before proceeding
            (use only when the server is confirmed stopped but locks remain).
        """
        if not old_name or not new_name:
            raise ValueError("old_name and new_name must be non-empty")
        if old_name == new_name:
            raise ValueError("old_name and new_name are identical")

        self._advise_run_as_owner()
        self.assert_not_running(remove_locks=remove_locks)

        print(f"Base folder: {self.base_dir}")
        print(f"World: {self.world_name} ({self.world.world_dir})")
        print(f"Renaming '{old_name}' → '{new_name}'")
        if dry_run:
            print("DRY RUN — no files will be modified")

        # --- 1. Player data file (must exist unless --force) ---
        player_dat = self.world.player_data_path(old_name)
        uuid_mode = self.world.uses_uuids()

        if uuid_mode:
            print(
                "World appears to use UUID player data — "
                "world folder will not be modified."
            )
        else:
            if player_dat.is_file():
                new_dat = self.world.player_data_path(new_name)
                if new_dat.exists() and not dry_run:
                    raise FileExistsError(
                        f"Target player data already exists: {new_dat}"
                    )
                print(f"Renaming player data: {player_dat.name} → {new_dat.name}")
                if not dry_run:
                    self._backup(player_dat)
                    player_dat.rename(new_dat)
            else:
                msg = (
                    f"Player data file not found: {player_dat}\n"
                    "Use --force to continue anyway "
                    "(other files will still be processed)."
                )
                if not force:
                    raise FileNotFoundError(msg)
                print(f"WARNING: {msg}")

        # --- 2. Walk and process other files ---
        modified: List[Path] = []
        warned: Set[Path] = set()

        for path in self._iter_candidate_files():
            # Skip the world entirely when it uses UUIDs
            if uuid_mode and self._is_under(path, self.world.world_dir):
                continue
            # Skip logs
            if self._is_log(path):
                continue

            try:
                if self._process_file(
                    path, old_name, new_name, dry_run=dry_run
                ):
                    modified.append(path)
            except sqlite3.Error:
                # Not a valid SQLite database
                if self._file_contains(path, old_name):
                    warned.add(path)
                continue
            except Exception:
                # Unexpected — fail hard
                raise

            # Unhandled files that still contain the name
            if path not in modified and self._file_contains(path, old_name):
                ext = path.suffix.lower()
                if ext not in TEXT_EXTENSIONS | SQLITE_EXTENSIONS and not (
                    ext == ".dat" and HAS_NBTLIB
                ):
                    warned.add(path)

        # --- Summary ---
        print(f"\nModified {len(modified)} file(s).")
        if modified and not dry_run:
            for p in modified:
                print(f"  {p.relative_to(self.base_dir)}")
        if warned:
            print(
                f"\nWARNING: {len(warned)} file(s) contain '{old_name}' "
                "but were not modified"
            )
            print(
                "(unknown format / extension, or binary that could not be "
                "safely rewritten):"
            )
            for p in sorted(warned):
                print(f"  {p.relative_to(self.base_dir)}")
        else:
            print("No unhandled files containing the old name were found.")

    # ------------------------------------------------------------------ helpers

    def _advise_run_as_owner(self) -> None:
        """Print a reminder to run as the user that owns the server files."""
        try:
            import os
            import pwd
            st = self.base_dir.stat()
            owner = pwd.getpwuid(st.st_uid).pw_name
            current = pwd.getpwuid(os.getuid()).pw_name
            if current != owner:
                print(
                    f"NOTE: Server files are owned by '{owner}'. "
                    f"You are running as '{current}'. "
                    "Run this script as the file owner to avoid permission errors."
                )
        except Exception:
            pass

    def assert_not_running(self, *, remove_locks: bool = False) -> None:
        """Refuse to operate if the server appears to be running.

        Checks common lock files. If locks exist and ``remove_locks`` is False,
        raises RuntimeError and tells the user about the flag. Also notes
        Pterodactyl/Wings presence when detectable.

        :param remove_locks: If True, delete known lock files and continue.
        """
        locks = self._find_lock_files()
        pterodactyl_note = self._pterodactyl_note()

        if locks:
            if remove_locks:
                for lock in locks:
                    print(f"Removing lock: {lock.relative_to(self.base_dir)}")
                    lock.unlink(missing_ok=True)
                print("Locks removed. Proceeding (server is assumed stopped).")
            else:
                msg = (
                    "Server appears to be running (lock file(s) present):\n"
                    + "\n".join(f"  {p.relative_to(self.base_dir)}" for p in locks)
                    + "\n\nStop the server first. If the server is already stopped "
                    "and these are stale locks, re-run with --remove-locks."
                )
                if pterodactyl_note:
                    msg += f"\n\n{pterodactyl_note}"
                raise RuntimeError(msg)

        if pterodactyl_note:
            print(f"NOTE: {pterodactyl_note}")

    def _find_lock_files(self) -> list[Path]:
        """Return paths of known Minecraft lock files that currently exist."""
        candidates = [
            self.base_dir / "server.lock",
            self.world.world_dir / "session.lock",
            self.world.world_dir / "session.lock.dat",
        ]
        # Also check common dimension session locks
        for dim in getattr(self.world, "dimensions", []):
            candidates.append(dim.dim_dir / "session.lock")
        return [p for p in candidates if p.is_file()]

    def _pterodactyl_note(self) -> str | None:
        """Return a note if Pterodactyl/Wings appears to be on this machine."""
        indicators = [
            Path("/etc/pterodactyl"),
            Path("/var/lib/pterodactyl"),
            Path("/usr/local/bin/wings"),
            Path("/srv/daemon"),
        ]
        found = [p for p in indicators if p.exists()]
        if not found:
            return None
        return (
            "Pterodactyl/Wings appears to be installed on this machine "
            f"(found {found[0]}). Ensure the server is stopped in the panel "
            "before modifying files. This script cannot query the Wings API."
        )

    def _iter_candidate_files(self):
        """Yield files under the base folder, skipping obvious non-candidates."""
        skip_dirs = {
            ".git",
            "__pycache__",
            "logs",
            "Log",
            "crash-reports",
        }
        for path in self.base_dir.rglob("*"):
            if not path.is_file():
                continue
            if path.name.endswith(BACKUP_SUFFIX):
                continue
            if any(part in skip_dirs for part in path.parts):
                continue
            yield path

    def _is_under(self, path: Path, parent: Path) -> bool:
        try:
            path.relative_to(parent)
            return True
        except ValueError:
            return False

    def _is_log(self, path: Path) -> bool:
        name = path.name.lower()
        if name.endswith(".log") or ".log." in name:
            return True
        parent = path.parent.name.lower()
        return parent in {"log", "logs", "crash-reports"}

    def _file_contains(self, path: Path, needle: str) -> bool:
        """Cheap check whether the file contains the username (as bytes)."""
        try:
            data = path.read_bytes()
        except OSError:
            return False
        return needle.encode("utf-8") in data

    def _backup(self, path: Path) -> None:
        bak = Path(str(path) + BACKUP_SUFFIX)
        if not bak.exists():
            shutil.copy2(path, bak)

    def _process_file(
        self, path: Path, old_name: str, new_name: str, *, dry_run: bool
    ) -> bool:
        """Return True if the file was (or would be) modified."""
        ext = path.suffix.lower()

        if ext in TEXT_EXTENSIONS:
            return self._replace_text(path, old_name, new_name, dry_run=dry_run)

        if ext in SQLITE_EXTENSIONS:
            return self._replace_sqlite(
                path, old_name, new_name, dry_run=dry_run
            )

        if ext == ".dat" and HAS_NBTLIB:
            return self._replace_nbt(path, old_name, new_name, dry_run=dry_run)

        return False

    def _replace_text(
        self, path: Path, old_name: str, new_name: str, *, dry_run: bool
    ) -> bool:
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            return False
        if old_name not in text:
            return False
        new_text = text.replace(old_name, new_name)
        if new_text == text:
            return False
        print(f"  text: {path.relative_to(self.base_dir)}")
        if not dry_run:
            self._backup(path)
            path.write_text(new_text, encoding="utf-8")
        return True

    def _replace_sqlite(
        self, path: Path, old_name: str, new_name: str, *, dry_run: bool
    ) -> bool:
        """Update text columns that equal old_name.

        Raises sqlite3.Error if the file is not a valid SQLite database.
        """
        try:
            probe = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
        except sqlite3.Error:
            raise
        try:
            cur = probe.cursor()
            cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
            tables = [row[0] for row in cur.fetchall()]
        finally:
            probe.close()

        if not tables:
            return False

        matches: list[tuple[str, str]] = []
        probe = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
        try:
            cur = probe.cursor()
            for table in tables:
                if not re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", table):
                    continue
                cur.execute(f"PRAGMA table_info({table})")
                cols = [
                    row[1]
                    for row in cur.fetchall()
                    if row[2]
                    and str(row[2]).upper()
                    in ("TEXT", "VARCHAR", "CHAR", "CLOB")
                ]
                for col in cols:
                    if not re.match(r"^[A-Za-z_][A-Za-z0-9_]*$", col):
                        continue
                    cur.execute(
                        f"SELECT COUNT(*) FROM {table} WHERE {col} = ?",
                        (old_name,),
                    )
                    if cur.fetchone()[0]:
                        matches.append((table, col))
        finally:
            probe.close()

        if not matches:
            return False

        print(f"  sqlite: {path.relative_to(self.base_dir)}")
        if dry_run:
            return True

        self._backup(path)
        conn = sqlite3.connect(path)
        try:
            cur = conn.cursor()
            for table, col in matches:
                cur.execute(
                    f"UPDATE {table} SET {col} = ? WHERE {col} = ?",
                    (new_name, old_name),
                )
            conn.commit()
        finally:
            conn.close()
        return True

    def _replace_nbt(
        self, path: Path, old_name: str, new_name: str, *, dry_run: bool
    ) -> bool:
        if not HAS_NBTLIB:
            return False
        try:
            nbt_file = nbtlib.load(path)
        except Exception:
            return False

        changed = _replace_strings_in_tag(nbt_file, old_name, new_name)
        if not changed:
            return False
        print(f"  nbt: {path.relative_to(self.base_dir)}")
        if not dry_run:
            self._backup(path)
            nbt_file.save()
        return True


def _replace_strings_in_tag(tag, old_name: str, new_name: str) -> bool:
    """Recursively replace string values equal to old_name.

    :return: True if any replacement occurred.
    """
    changed = False
    if isinstance(tag, nbtlib.Compound):
        for key in list(tag.keys()):
            value = tag[key]
            if isinstance(value, nbtlib.String) and str(value) == old_name:
                tag[key] = nbtlib.String(new_name)
                changed = True
            elif _replace_strings_in_tag(value, old_name, new_name):
                changed = True
    elif isinstance(tag, nbtlib.List):
        for i, item in enumerate(tag):
            if isinstance(item, nbtlib.String) and str(item) == old_name:
                tag[i] = nbtlib.String(new_name)
                changed = True
            elif _replace_strings_in_tag(item, old_name, new_name):
                changed = True
    elif isinstance(tag, nbtlib.String) and str(tag) == old_name:
        return True
    return changed
