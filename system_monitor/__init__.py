import psutil
import yaml
import os
from core.logger import setup_logger
from email_automation import EmailManager

# Initialize standardized logger
logger = setup_logger("SystemMonitor")

class SystemMonitor:
    def __init__(self):
        # 1. Setup paths and load configuration
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        config_path = os.path.join(project_root, "config.yaml")
        
        try:
            with open(config_path, "r") as f:
                self.config = yaml.safe_load(f)
            
            self.settings = self.config['system_monitor']
            # Initialize the Email tool for alerts
            self.email_bot = EmailManager()
            logger.info("System Monitor linked to hardware and alert thresholds.")
        except Exception as e:
            logger.error(f"Initialization Error: {e}")
            # Fallback settings if config fails
            self.settings = {'cpu_threshold': 80, 'ram_threshold': 80}
            self.email_bot = None

    def get_live_metrics(self):
        """
        Fetches live hardware data. 
        Named 'get_live_metrics' to match the calls in gui/app.py.
        """
        try:
            # interval=None makes it non-blocking for the GUI
            cpu = psutil.cpu_percent(interval=None)
            ram = psutil.virtual_memory().percent
            disk = psutil.disk_usage('/').percent
            
            # Determine status based on thresholds
            status = "Healthy"
            if cpu > self.settings['cpu_threshold'] or ram > self.settings['ram_threshold']:
                status = "⚠️ WARNING"

            return {
                "cpu": f"{cpu}%",
                "ram": f"{ram}%",
                "disk": f"{disk}%",
                "status": status,
                "raw_cpu": cpu, # Keep raw numbers for alert logic
                "raw_ram": ram
            }
        except Exception as e:
            logger.error(f"Hardware read error: {e}")
            return {"cpu": "N/A", "ram": "N/A", "disk": "N/A", "status": "Error"}

    def check_and_alert(self, callback_func=None):
        """
        Logic to send email if thresholds are exceeded.
        Can be called by the GUI or a background scheduler.
        """
        stats = self.get_live_metrics()
        
        alerts = []
        if stats.get('raw_cpu', 0) > self.settings['cpu_threshold']:
            alerts.append(f"High CPU: {stats['cpu']}")
        
        if stats.get('raw_ram', 0) > self.settings['ram_threshold']:
            alerts.append(f"High RAM: {stats['ram']}")

        if alerts:
            message = " | ".join(alerts)
            logger.warning(f"ALERT TRIGGERED: {message}")
            
            if callback_func:
                callback_func(f"⚠️ SYSTEM ALERT: {message}", "error")
            
            if self.email_bot:
                try:
                    self.email_bot.send_email(
                        recipient=self.config['email']['sender_email'],
                        subject="⚠️ System Performance Alert",
                        template_name="default_alert.html",
                        context={
                            "name": "Admin",
                            "status_message": f"Thresholds exceeded: {message}"
                        }
                    )
                except Exception as e:
                    logger.error(f"Failed to send alert email: {e}")

if __name__ == "__main__":
    # Internal test
    monitor = SystemMonitor()
    print("--- Live System Check ---")
    print(monitor.get_live_metrics())