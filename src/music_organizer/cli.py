import logging
import os
from pathlib import Path
from .scanner import scan_directory
from .summary import save_summary_to_json
from .organizer import organize_files

log = logging.getLogger(__name__)

def run():
    print("Welcome to the Music Playlist Organizer!")
    music_directory = input("Enter the path to your music directory: ").strip().strip('"')
    output_directory = input("Enter the path for the organized music directory: ").strip().strip('"')

    if not os.path.exists(music_directory):
        print("Invalid music directory path.")
        log.error("Invalid music directory: %s", music_directory)
        return

    if not output_directory:
        print("Invalid output directory path.")
        log.error("Empty output directory.")
        return

    music_files = scan_directory(music_directory)
    if not music_files:
        print("No music files found.")
        log.warning("No music files found in %s", music_directory)
        return

    print(f"Found {len(music_files)} music files.")

    summary_path = Path("output/music_summary.json")
    save_summary_to_json(music_files, summary_path)

    organize_files(music_files, output_directory)
    print("Music organization complete!")
    log.info("Completed successfully.")