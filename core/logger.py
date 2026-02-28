import logging
import os
from datetime import datetime

def setup_logger(name):
    """
    Creates a standardized logger for any module in the suite.
    Ensures logs are saved to the 'data/logs/' directory.
    """
    # 1. Establish the project root directory
    # This allows us to find the 'data' folder from anywhere
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    log_dir = os.path.join(base_dir, "data", "logs")
    
    # 2. Ensure the logs directory exists
    os.makedirs(log_dir, exist_ok=True)

    logger = logging.getLogger(name)
    
    # Prevent duplicate handlers if the module is re-imported
    if not logger.handlers:
        logger.setLevel(logging.INFO)

        # 3. Define professional format for UI and File
        formatter = logging.Formatter('%(asctime)s | %(name)-15s | %(levelname)-8s | %(message)s',
                                    datefmt='%Y-%m-%d %H:%M:%S')

        # 4. File Handler: Saves logs to a file in data/logs
        log_filename = os.path.join(log_dir, f"{datetime.now().strftime('%Y-%m-%d')}.log")
        file_handler = logging.FileHandler(log_filename)
        file_handler.setFormatter(formatter)

        # 5. Console Handler: Prints logs to terminal
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        # 6. Add handlers to logger
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger