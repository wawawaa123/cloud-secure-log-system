import os
import logging
from dotenv import load_dotenv
from logtail import LogtailHandler

load_dotenv()

TOKEN = os.getenv("LOGTAIL_TOKEN")

logger = logging.getLogger("CloudLog")
logger.setLevel(logging.INFO)

# Hindari handler ganda saat Flask debug reload
logger.handlers.clear()

handler = LogtailHandler(
    source_token=TOKEN,
    host="https://s2610117.eu-central-1a.betterstackdata.com"
)

console = logging.StreamHandler()

logger.addHandler(handler)
logger.addHandler(console)

logger.propagate = False

logger.info("Tes koneksi Better Stack")