import os
import shutil
from core.logger import setup_logger

# Standardized logger
logger = setup_logger("FileOrganizer")

class FileOrganizer:
    def __init__(self, watch_path, organize_path):
        """Initializes source and destination paths."""
        self.watch_path = watch_path
        self.organize_path = organize_path
        
        # Ensure folders exist in the data directory
        os.makedirs(self.watch_path, exist_ok=True)
        os.makedirs(self.organize_path, exist_ok=True)
        logger.info(f"File Organizer linked to {self.watch_path}")

    def organize(self):
        """Moves files from watch to organize folder."""
        try:
            # Get list of files only (no folders)
            files = [f for f in os.listdir(self.watch_path) 
                     if os.path.isfile(os.path.join(self.watch_path, f))]
            
            if not files:
                logger.info("Watch folder is empty. Nothing to move.")
                return False

            for file in files:
                shutil.move(os.path.join(self.watch_path, file), 
                            os.path.join(self.organize_path, file))
                logger.info(f"SUCCESS: Moved {file}")
            return True
        except Exception as e:
            logger.error(f"Organization error: {e}")
            return False