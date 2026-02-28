import schedule
import time
import threading
from core.logger import setup_logger

logger = setup_logger("Scheduler")

class TaskScheduler:
    def __init__(self):
        self.running = False
        self.thread = None

    def add_job(self, task_func, seconds=10):
        """Schedules a task to run every X seconds."""
        schedule.every(seconds).seconds.do(task_func)
        logger.info(f"Task {task_func.__name__} scheduled every {seconds}s.")

    def start(self):
        """Runs the scheduler in a background thread."""
        if not self.running:
            self.running = True
            self.thread = threading.Thread(target=self._run_continuously, daemon=True)
            self.thread.start()
            logger.info("Scheduler background thread started.")

    def _run_continuously(self):
        while self.running:
            schedule.run_pending()
            time.sleep(1)