import logging
import os
from pathlib import Path

log = logging.getLogger(__name__)

def scan_directory(directory: str | Path, extensions=(".mp3", ".flac", ".wav")) -> list[str]:
    directory = str(directory)
    music_files: list[str] = []

    log.info("Scanning directory: %s", directory)

    for root, _, files in os.walk(directory):
        for file in files:
            if file.lower().endswith(extensions):
                music_files.append(os.path.join(root, file))

    log.info("Scan complete. Found %d music files.", len(music_files))
    return music_files