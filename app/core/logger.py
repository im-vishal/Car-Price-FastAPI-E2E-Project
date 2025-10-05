from pathlib import Path
import logging
import sys


def setup_logging():
    logging_str = "[%(asctime)s: %(levelname)s: %(module)s: %(message)s]"
    log_dir = Path("logs")
    log_filepath = log_dir /  "running_logs.log"
    log_dir.mkdir(exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format=logging_str,
        handlers=[
            logging.FileHandler(log_filepath),
            logging.StreamHandler(sys.stdout)
        ]
    )
    logger = logging.getLogger("mlProjectLogger")
    return logger

logger = setup_logging()