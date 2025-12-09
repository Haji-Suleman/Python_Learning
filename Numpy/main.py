import logging

# Configure logging
logging.basicConfig(
    filename="app.log",  # Save logs to a file
    level=logging.INFO,  # Minimum level to log
    format="%(asctime)s - %(levelname)s - %(message)s",
)

logging.info("Program started")  # Normal message
logging.warning("Low disk space")  # Warning
logging.error("File not found!")  # Error
#this is myth that 