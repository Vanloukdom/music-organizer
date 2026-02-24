import logging
import os
import shutil
from pathlib import Path
from .metadata import extract_metadata

log = logging.getLogger(__name__)

def safe_name(name: str) -> str:
    # évite certains caractères problématiques Windows
    bad = '<>:"/\\|?*'
    cleaned = "".join("_" if c in bad else c for c in name).strip()
    return cleaned or "Unknown"

def organize_files(music_files: list[str], output_directory: str | Path, dry_run: bool = False) -> int:
    output_directory = Path(output_directory)
    moved = 0

    for file in music_files:
        metadata = extract_metadata(file)
        if not metadata:
            continue

        artist = safe_name(metadata["artist"])
        album = safe_name(metadata["album"])

        album_folder = output_directory / artist / album
        destination = album_folder / Path(file).name

        album_folder.mkdir(parents=True, exist_ok=True)

        # éviter d'écraser un fichier existant
        if destination.exists():
            stem, suffix = destination.stem, destination.suffix
            i = 1
            while True:
                candidate = album_folder / f"{stem} ({i}){suffix}"
                if not candidate.exists():
                    destination = candidate
                    break
                i += 1

        if dry_run:
            log.info("[DRY-RUN] Would move: %s -> %s", file, destination)
        else:
            shutil.move(file, str(destination))
            log.info("Moved: %s -> %s", file, destination)

        moved += 1

    log.info("Organization finished. Files processed: %d", moved)
    return moved