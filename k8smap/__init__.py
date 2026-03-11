import logging


logging.basicConfig(level=logging.INFO, format="[%(asctime)s] %(levelname)-8s (%(name)s): %(message)s")
logging.getLogger("httpx").setLevel(logging.WARNING)
