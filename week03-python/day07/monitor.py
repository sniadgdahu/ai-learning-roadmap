import time
import logging

# 配置日志
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

logging.info("Python program started")

while True:
    print("Program is running...")
    logging.info("Program is running")

    time.sleep(2)