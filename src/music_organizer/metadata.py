import logging
from mutagen import File

log = logging.getLogger(__name__)

def extract_metadata(file_path: str) -> dict | None:
    try:
        audio = File(file_path, easy=True)
        if audio is None:
            log.warning("Mutagen could not read file: %s", file_path)
            return None

        def get_tag(tag: str, default: str) -> str:
            return audio.get(tag, [default])[0] if hasattr(audio, "get") else default

        meta = {
            "title": get_tag("title", "Unknown Title"),
            "artist": get_tag("artist", "Unknown Artist"),
            "album": get_tag("album", "Unknown Album"),
            "genre": get_tag("genre", "Unknown Genre"),
        }

        log.debug("Metadata for %s: %s", file_path, meta)
        return meta

    except Exception as e:
        log.exception("Error extracting metadata for %s: %s", file_path, e)
        return None