import logging
logging.basicConfig(level=logging.DEBUG,format="%(asctime)s -- %(levelname)s -- %(message)s")
logging.debug("Debug info of Dinosaur movie")
logging.info("Bookings info")
logging.warning("High traffic")
logging.error("Something went wrong")
logging.critical("server has crashed try later")
