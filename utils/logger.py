import logging
from pathlib import Path


LOG_FOLDER = Path("logs")
LOG_FOLDER.mkdir(exist_ok=True)

LOG_FILE = LOG_FOLDER / "app.log"


logging.basicConfig(
    filename=str(LOG_FILE),
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


def info(message):
    logging.info(message)
    print("[INFO]", message)


def warning(message):
    logging.warning(message)
    print("[WARNING]", message)


def error(message):
    logging.error(message)
    print("[ERROR]", message)