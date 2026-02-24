import json
import logging
from pathlib import Path
from .metadata import extract_metadata

log = logging.getLogger(__name__)

def save_summary_to_json(music_files: list[str], output_file: str | Path) -> int:
    output_file = Path(output_file)
    output_file.parent.mkdir(parents=True, exist_ok=True)

    summary: list[dict] = []

    for file in music_files:
        metadata = extract_metadata(file)
        if metadata:
            summary.append(metadata)

    with output_file.open("w", encoding="utf-8") as f:
        json.dump(summary, f, indent=4, ensure_ascii=False)

    log.info("Summary saved to %s (%d entries)", output_file, len(summary))
    return len(summary)