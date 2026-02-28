import schedule
import time
import threading
from core.logger import setup_logger

logger = setup_logger("TaskScheduler")

class TaskScheduler:
    def __init__(self):
        self.running = False
        self.thread = None
        logger.info("Task Scheduler initialized.")

    def add_job(self, task_func, interval_minutes=60):
        """Schedules a specific function to run at intervals."""
        schedule.every(interval_minutes).minutes.do(task_func)
        logger.info(f"Job added: {task_func.__name__} every {interval_minutes} mins.")

    def run_continuously(self):
        """Starts the scheduler in a background thread."""
        if not self.running:
            self.running = True
            self.thread = threading.Thread(target=self._run_loop, daemon=True)
            self.thread.start()
            logger.info("Background scheduler thread started.")

    def _run_loop(self):
        while self.running:
            schedule.run_pending()
            time.sleep(1)