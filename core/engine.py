from core.logger import setup_logger
import time

logger = setup_logger("WorkflowEngine")

class WorkflowEngine:
    def __init__(self):
        # We no longer import at the top. 
        # This ensures main.py can finish loading the engine without crashing.
        self.scraper = None
        self.monitor = None
        logger.info("Workflow Engine initialized (Lazy Loading Mode).")

    def _load_modules(self):
        """Internal helper to load modules only when needed."""
        try:
            if self.scraper is None:
                from file_organizer.web_scraper import WebScraper
                self.scraper = WebScraper()
            if self.monitor is None:
                from file_organizer.system_monitor import SystemMonitor
                self.monitor = SystemMonitor()
        except Exception as e:
            logger.error(f"Failed to load sub-modules: {e}")
            raise

    def run_workflow(self, tasks):
        """Sequential execution of automation tasks."""
        self._load_modules() # Load them only when the user clicks 'Run'
        
        for task in tasks:
            logger.info(f"Starting task: {task}")
            if task == "scrape":
                html = self.scraper.fetch_page("https://example.com")
                data = self.scraper.parse_titles(html)
                self.scraper.export_data(data)
            elif task == "monitor":
                logger.info("System monitor check triggered via workflow.")
            
            time.sleep(1)