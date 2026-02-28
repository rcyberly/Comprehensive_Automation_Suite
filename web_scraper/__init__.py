import requests
from bs4 import BeautifulSoup
import yaml
import os
import time
import random
from core.logger import setup_logger

# Initialize the standardized logger
logger = setup_logger("WebScraper")

class WebScraper:
    def __init__(self):
        # 1. Load configuration from the root directory
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        config_path = os.path.join(project_root, "config.yaml")
        
        # Default sources for the demo
        self.sources = ["https://www.google.com", "https://www.github.com", "https://www.python.org"]
        
        try:
            with open(config_path, "r") as f:
                self.config = yaml.safe_load(f)['web_scraper']
            logger.info("Web Scraper initialized with config.yaml settings.")
        except Exception as e:
            logger.error(f"Failed to load scraper config: {e}")
            # Fallback configuration
            self.config = {"timeout": 10, "user_agents": ["Mozilla/5.0"]}

    def run_live_scrape(self, callback_func):
        """
        Performs a real scrape of the sources and sends live updates to the GUI console.
        """
        callback_func("🚀 Initializing Web Extraction Engine...", "accent")
        
        for url in self.sources:
            try:
                callback_func(f"🌐 Requesting: {url}", "text")
                
                # Setup headers from config
                headers = {'User-Agent': self.config['user_agents'][0]}
                
                # Perform the actual request
                response = requests.get(url, headers=headers, timeout=self.config['timeout'])
                response.raise_for_status()
                
                # Parse the HTML
                soup = BeautifulSoup(response.text, 'html.parser')
                title = soup.title.string.strip() if soup.title else "No Title Found"
                
                # Update UI with success
                callback_func(f"✅ SUCCESS: {title}", "success")
                logger.info(f"Scraped {url} | Title: {title}")
                
                # Small delay to prevent IP blocking and make the UI look active
                time.sleep(1) 
                
            except Exception as e:
                callback_func(f"❌ Error accessing {url}: {str(e)[:50]}...", "error")
                logger.error(f"Error scraping {url}: {e}")

        callback_func("🏁 Web Extraction Job Completed.", "accent")

if __name__ == "__main__":
    # Internal test for terminal use
    scraper = WebScraper()
    # Mock callback for testing
    def mock_cb(msg, tag): print(f"[{tag}] {msg}")
    scraper.run_live_scrape(mock_cb)