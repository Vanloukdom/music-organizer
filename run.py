from src.music_organizer.logging_config import setup_logging
from src.music_organizer.cli import run

if __name__ == "__main__":
    setup_logging(level="INFO")  # DEBUG si tu veux plus de détails
    run()