import logging
logging.basicConfig(level=logging.DEBUG ,
                    format='%(asctime)s - %(levelname)s - %(message)s',
                    handlers=[
                        logging.FileHandler("app.log"),
                        logging.StreamHandler()
                    ])  # From documentation , so that we can get the messages with level < warnings


logging.debug("This is a debug message ") ## Level increases as we go down 
logging.info("This is an info message ")
logging.warning("This is a warning")
logging.error("We encountered an error !")
logging.critical("The situation is now critical.")


# We will be using the helper file now 
import helper # This will now log the contents from the helper module as described over there 