import smtplib
import yaml
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from jinja2 import Environment, FileSystemLoader
from core.logger import setup_logger

logger = setup_logger("EmailManager")

class EmailManager:
    def __init__(self):
        # 1. Establish absolute path to the project root
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        
        # 2. Load config.yaml using stable path
        config_path = os.path.join(project_root, "config.yaml")
        with open(config_path, "r") as f:
            full_config = yaml.safe_load(f)
            self.config = full_config['email']
        
        # 3. Setup Jinja2 to load templates from the root templates/ folder
        template_dir = os.path.join(project_root, 'templates')
        self.env = Environment(loader=FileSystemLoader(template_dir))

    def send_email(self, recipient, subject, template_name, context):
        """
        Sends an HTML email using a template.
        context: A dictionary of variables to fill in the template.
        """
        try:
            # Load and render the HTML template
            template = self.env.get_template(template_name)
            html_content = template.render(context)

            # Setup the email message
            msg = MIMEMultipart()
            msg['From'] = self.config['sender_email']
            msg['To'] = recipient
            msg['Subject'] = subject
            msg.attach(MIMEText(html_content, 'html'))

            # Connect to SMTP server and send
            with smtplib.SMTP(self.config['smtp_server'], self.config['smtp_port']) as server:
                server.starttls()  # Secure the connection
                server.login(self.config['sender_email'], self.config['password'])
                server.send_message(msg)
            
            logger.info(f"Email successfully sent to {recipient}")
            return True

        except Exception as e:
            logger.error(f"Failed to send email: {e}")
            return False

if __name__ == "__main__":
    # Quick test environment
    print("--- 📧 Email Manager Test Sequence ---")
    bot = EmailManager()
    # Note: Requires templates/default_alert.html to exist
    # bot.send_email("test@example.com", "System Test", "default_alert.html", {"name": "Admin", "status_message": "Test successful"})