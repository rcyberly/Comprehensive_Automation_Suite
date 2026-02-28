import yaml
import os
from core.logger import setup_logger

logger = setup_logger("ConfigLoader")

def load_config(config_path="config.yaml"):
    """
    Reads the central YAML configuration file with error handling and defaults.
    """
    # 1. Check if file exists
    if not os.path.exists(config_path):
        logger.error(f"Configuration file not found at: {config_path}")
        return get_defaults()

    try:
        with open(config_path, "r") as f:
            config_data = yaml.safe_load(f)
            
            if not config_data:
                logger.warning("Configuration file is empty. Using defaults.")
                return get_defaults()

            # 2. Validate and merge with defaults to prevent KeyErrors
            final_config = get_defaults()
            final_config.update(config_data)
            
            logger.info("Configuration loaded and validated successfully.")
            return final_config

    except yaml.YAMLError as e:
        logger.error(f"Error parsing YAML file: {e}")
        return get_defaults()
    except Exception as e:
        logger.error(f"Unexpected error loading config: {e}")
        return get_defaults()

def get_defaults():
    """
    Provides fallback settings if the config.yaml is broken or missing sections.
    Ensures Weeks 1-6 keys always exist.
    """
    return {
        "app_name": "Automation Suite",
        "version": "1.0.0",
        "file_organizer": {"source_dir": "./Downloads", "rules": []},
        "web_scraper": {"timeout": 10, "retry_attempts": 3},
        "email": {"smtp_server": "smtp.gmail.com", "smtp_port": 587},
        "system_monitor": {"cpu_threshold": 85, "ram_threshold": 90},
        "workflow_engine": {"auto_save_results": True, "chain_tasks": []},
        "gui_settings": {"theme": "clam", "window_size": "1000x800"}
    }