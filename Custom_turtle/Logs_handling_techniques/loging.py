import logging
logging.basicConfig(level=logging.DEBUG,format="%(asctime)s -- %(levelname)s -- %(message)s")
logging.debug("Debug information")
logging.info("Bookings information")
logging.warning("High traffic")
logging.error("Something went wrong")
logging.critical("Server has crashed")

