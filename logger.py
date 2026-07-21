import os
import logging
from dotenv import load_dotenv
from logtail import LogtailHandler

# ==========================
# Load Environment
# ==========================

load_dotenv()

TOKEN = os.getenv("LOGTAIL_TOKEN")

# ==========================
# Logger
# ==========================

logger = logging.getLogger("LemonSecure")

logger.setLevel(logging.INFO)

logger.handlers.clear()

logger.propagate = False

# ==========================
# Formatter
# ==========================

formatter = logging.Formatter(
    "[%(asctime)s] %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

# ==========================
# Console Handler
# ==========================

console_handler = logging.StreamHandler()

console_handler.setFormatter(formatter)

logger.addHandler(console_handler)

# ==========================
# Better Stack Handler
# ==========================

if TOKEN:

    logtail_handler = LogtailHandler(
        source_token=TOKEN,
        host="https://s2610117.eu-central-1a.betterstackdata.com"
    )

    logger.addHandler(logtail_handler)

    logger.info("Better Stack Logger Connected")

else:

    logger.warning("LOGTAIL_TOKEN not found. Running with console logging only.")