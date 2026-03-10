import logging
import os

LOG_FILE = "logs/activity.log"

os.makedirs("logs", exist_ok=True)


logging.basicConfig(
    filename = LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

def log_event(message):
    logging.info(message)
    