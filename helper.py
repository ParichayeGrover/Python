import logging
logger=logging.getLogger(__name__)
# This creates a logger with the name of the module 
logger.info("Helper is here !") 
# To stop the propagation we can use : 


# logger.propagate=False
logger.info("Nothing will be logged from here on if propagate is false ")


# How to log into streams(Terminal) and create a log file is done using helper 2
