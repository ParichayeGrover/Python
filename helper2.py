import logging
logger=logging.getLogger(__name__)

# Creating handlers : 
stream_h=logging.StreamHandler()
file_h=logging.FileHandler("file.log")

# Levels and Formats : 
stream_h.setLevel(logging.WARNING) # stream_h will only handle warnings and above
file_h.setLevel(logging.ERROR)

formatter=logging.Formatter('%(name)s, %(levelname)s, %(message)s')
stream_h.setFormatter(formatter)
file_h.setFormatter(formatter)

logger.addHandler(stream_h)
logger.addHandler(file_h)


logger.warning("This is a warning")
logger.debug("Debuging")
logger.error("There is an error")
logger.critical("Critical !")



