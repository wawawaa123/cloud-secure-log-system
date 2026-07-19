import time
import logging
from logtail import LogtailHandler

TOKEN = "PASTE_SOURCE_TOKEN_BARU_DI_SINI"

logger = logging.getLogger("test")
logger.setLevel(logging.INFO)

handler = LogtailHandler(source_token=TOKEN)
logger.addHandler(handler)

logger.info("HELLO DARI TEST_LOG")

print("Log dikirim, tunggu 10 detik...")
time.sleep(10)