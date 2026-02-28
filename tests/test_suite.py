import unittest
import os
import yaml

class TestAutomationSuite(unittest.TestCase):
    def test_config_exists(self):
        """Check if config.yaml is present."""
        self.assertTrue(os.path.exists("config.yaml"))

    def test_yaml_structure(self):
        """Check if YAML is valid and has required keys."""
        with open("config.yaml", "r") as f:
            data = yaml.safe_load(f)
        self.assertIn('file_organizer', data)
        self.assertIn('web_scraper', data)

    def test_log_directory(self):
        """Ensure the logs directory was created by the logger."""
        self.assertTrue(os.path.exists("data/logs"))

if __name__ == '__main__':
    unittest.main()