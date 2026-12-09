"""Rename a Minecraft username in an old (pre-UUID) server directory.

Operates on the server base folder (parent of the world folder). Detects the
world name from server.properties (level-name). Renames the player data file
first; if it is missing, exits with an error unless --force is given.

Text files with known extensions are edited via exact string replacement.
SQLite databases are opened and text columns updated. NBT .dat files are
rewritten with nbtlib if available (optional dependency: pip install nbtlib).
Files with unknown extensions that contain the old name are listed at the end
(not modified). Log files are skipped.

Backups are created as <original>.rename-mc-user.bak only if that backup does
not already exist.
"""

from __future__ import annotations

import argparse
import sys
from typing import List, Optional

from moremc.mcinstance import McInstance


def main(argv: Optional[List[str]] = None) -> int:
    """CLI entry point.

    :param argv: Argument list (defaults to sys.argv[1:]).
    :return: Exit code (0 on success, 1 on expected errors).
    """
    parser = argparse.ArgumentParser(
        description="Rename a Minecraft username in pre-UUID server files."
    )
    parser.add_argument("old_name", help="Current username")
    parser.add_argument("new_name", help="New username")
    parser.add_argument(
        "--force",
        action="store_true",
        help=(
            "Continue even if the player data file "
            "(world/players/OLD.dat) is missing"
        ),
    )
    parser.add_argument(
        "--base-dir",
        default=".",
        help="Server base directory (default: current directory)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would be changed without writing",
    )
    parser.add_argument(
        "--remove-locks",
        action="store_true",
        help=(
            "Delete known lock files (server.lock, session.lock) and continue. "
            "Use only when the server is stopped but stale locks remain."
        ),
    )
    args = parser.parse_args(argv)

    try:
        instance = McInstance(args.base_dir)
        instance.rename_user(
            args.old_name,
            args.new_name,
            force=args.force,
            dry_run=args.dry_run,
            remove_locks=args.remove_locks,
        )
    except (FileNotFoundError, ValueError, FileExistsError, RuntimeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    except Exception:
        # Unexpected — let the traceback surface (fail hard)
        raise
    return 0


if __name__ == "__main__":
    sys.exit(main())
