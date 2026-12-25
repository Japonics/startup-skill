#!/usr/bin/env python3
"""Packs every skill as a ZIP for upload to Claude (Settings, Skills) or another assistant.

    python3 scripts/package.py [skill ...]     writes dist/<skill>.zip
"""
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {"evals", "__pycache__"}


def main():
    wanted = set(sys.argv[1:])
    target = ROOT / "dist"
    target.mkdir(exist_ok=True)
    count = 0
    for folder in sorted((ROOT / "skills").iterdir()):
        if not (folder / "SKILL.md").is_file() or (wanted and folder.name not in wanted):
            continue
        with zipfile.ZipFile(target / f"{folder.name}.zip", "w", zipfile.ZIP_DEFLATED) as archive:
            for path in sorted(folder.rglob("*")):
                relative = path.relative_to(folder)
                if path.is_file() and not SKIP & set(relative.parts) and path.name != "sources.extra.json":
                    archive.write(path, Path(folder.name) / relative)
        count += 1
    print(f"{count} skills packed into {target}")


if __name__ == "__main__":
    main()
