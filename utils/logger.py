
import logging
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent


REPORTS_DIR = BASE_DIR / "reports"
REPORTS_DIR.mkdir(exist_ok=True)


logger = logging.getLogger("dummyjson")
logger.setLevel(logging.INFO)


if not logger.handlers:

    
    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    
    file_handler = logging.FileHandler(
        REPORTS_DIR / "qa.log",
        mode="a",
        encoding="utf-8"
    )
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
