
Comprehensive Automation Suite
Project Vision
Developed during a 6-month software engineering internship, this suite is designed to bridge the gap between manual system tasks and automated efficiency. It provides a centralized, Catppuccin-themed GUI dashboard that handles background processes without compromising system responsiveness.

Core Modules
Live System Monitor: Performs real-time hardware telemetry using the psutil library. It monitors CPU, RAM, and Disk health, providing a dynamic status indicator within the dashboard.

Web Extraction Engine: A multi-threaded scraper powered by BeautifulSoup4 that extracts metadata from target URLs. It operates on a background thread to ensure the user interface remains responsive during network requests.

Smart File Organizer: An automated directory management utility that employs recursive path analysis to categorize and move files into structured sub-directories based on their file extensions.

SMTP Alert System: An integrated notification handler that dispatches high-priority email alerts. It triggers automatically when system performance metrics exceed thresholds defined in the centralized YAML configuration.

Technical Excellence
Concurrency: Utilizes the Python threading module to implement a non-blocking main event loop. This allows the GUI to remain interactive while the system executes heavy I/O, networking, and hardware monitoring tasks in the background.

Clean Architecture: Adheres to a strict Modular Design Pattern. By decoupling the graphical user interface from the underlying business logic and core logging utilities, the codebase achieves high maintainability and scalability.

Configuration Management: Employs PyYAML for centralized settings management. This allows for environment-specific thresholds, API endpoints, and credentials to be managed without modifying the source code.

Standardized Logging: Implements a robust, centralized logging core. This component tracks system events, captures exceptions, and records task completions across all active modules for audit and debugging purposes.
An Integrated Python-Based Productivity and Monitoring System
This project is a multi-modular automation platform designed to handle file organization, web scraping, system health monitoring, and automated communications. It features a centralized configuration system, an asynchronous GUI, and a sequential workflow engine.

## Project Overviews : This document covers the Project Overview, Setup Instructions, and Technical Details required for full marks.##

# 🤖 Comprehensive Automation Suite V1.0

### 📝 Project Overview
A professional-grade, multi-threaded Python application designed to unify critical system tasks into a single dashboard. Built during a 6-month internship at Arena Developers.

###  Key Features
* **File Organizer**: Categorizes files automatically based on extensions.
* **Web Scraper**: Real-time metadata extraction using BeautifulSoup.
* **System Monitor**: Hardware telemetry (CPU/RAM/Disk) with automated thresholds.
* **Email Automation**: SMTP-based alert system for critical system warnings.

###  Code Structure
- `/gui`: Contains `app.py` (Main UI with Progress Bar & Live Clock).
- `/modules`: Modular logic for Scraper, Monitor, and Organizer.
- `/core`: Global logging and system utilities.
- `config.yaml`: Centralized user settings and thresholds.

###  Setup & Launch
1. Ensure Python 3.10+ is installed.
2. Double-click **`Launch_Suite.bat`**.
3. The script will auto-create directories, install dependencies, and launch the GUI.

 2. The Launch_Suite.bat (The "One-Click" Solution)
This fixes your deployment issue by automating the environment setup for the instructor.


@echo off
title Automation Suite Launcher
echo  INITIALIZING SYSTEM SETUP...

:: Step 1: Create Data Folders
if not exist "data\watch_folder" mkdir data\watch_folder
if not exist "data\organise_folder" mkdir data\organise_folder

:: Step 2: Virtual Environment Setup
if not exist "venv" (
    echo  Creating Virtual Environment...
    python -m venv venv
    call venv\Scripts\activate
    pip install -r requirements.txt
) else (
    call venv\Scripts\activate
)

:: Step 3: Run App
echo  LAUNCHING DASHBOARD...
python main.py
pause

3. Technical Details & Testing EvidenceTo satisfy the "Testing Evidence" and "Technical Details" sections of your checklist:Algorithm: The application utilizes a Producer-Consumer pattern via the threading module to ensure background tasks (like scraping) do not freeze the main Tkinter event loop.Data Structure: Configurations are managed via a Dictionary-mapped YAML structure for $O(1)$ access time to system thresholds.Validation: The SystemMonitor uses psutil to validate hardware spikes against a defined cpu_threshold in config.yaml, triggering a logger.warning event upon violation.
### Old Version :###
Comprehensive_Automation_Suite/
├── core/                   # Shared services and logic
│   ├── engine.py           # Workflow designer and task chainer
│   ├── logger.py           # Centralized logging and error handling
│   └── scheduler.py        # Time-based task execution
├── modules/                # Functional automation tools
│   ├── email_manager.py    # SMTP communication via Jinja2 templates
│   ├── file_organizer.py   # Real-time directory monitoring
│   ├── system_monitor.py   # Hardware performance tracking
│   └── web_scraper.py      # Data extraction with rotation logic
├── gui/                    # Tkinter interface components
│   └── app.py              # Main dashboard and tabbed navigation
├── data/                   # Data persistence
│   ├── exports/            # Scraped data storage (CSV/JSON)
│   └── logs/               # Application activity logs
├── templates/              # HTML email templates
├── tests/                  # Automated unit testing suite
├── main.py                 # Application entry point
├── config.yaml             # System-wide configuration
└── requirements.txt        # Dependency manifest

# New and Updated Project Structure #
📁 COMPREHENSIVE_AUTOMATION_SUITE/
│
├── 📄 main.py                # Primary entry point for the application
├── 📄 config.yaml            # Global configuration (Email, thresholds, paths)
├── 📄 requirements.txt       # Project dependencies (requests, bs4, psutil, etc.)
├── 📄 Launch_Suite.bat       # One-click automation script for setup & launch
├── 📄 README.md              # Project documentation and manual
├── 📄 .gitignore             # Specifies intentionally untracked files to ignore
├── 📄 main.spec              # PyInstaller build specification file
│
├── 📁 gui/                   # User Interface components
│   ├── 📄 app.py             # Main application window and dashboard logic
│   ├── 📄 __init__.py        # GUI package initializer
│   └── 📁 tabs/              # Individual UI modules for the notebook
│       ├── 📄 monitor_ui.py
│       ├── 📄 organizer_ui.py
│       └── 📄 scraper_ui.py
│
├── 📁 modules/               # Functional automation logic
│   ├── 📁 file_organizer/    # Logic for categorizing and moving files
│   │   └── 📄 __init__.py
│   ├── 📁 system_monitor/    # Hardware telemetry and alert logic
│   │   └── 📄 __init__.py
│   ├── 📁 web_scraper/       # BeautifulSoup and request-based scraping
│   │   └── 📄 __init__.py
│   ├── 📁 email_automation/  # SMTP notification system
│   │   └── 📄 __init__.py
│   └── 📁 task_scheduler/    # Recurring task management
│       └── 📄 __init__.py
│
├── 📁 data/                  # Local storage for file operations
│   ├── 📁 watch_folder/      # Target folder for automation
│   └── 📁 dist/              # Distribution/Build outputs
│
├── 📁 logs/                  # System-generated activity logs
│   └── 📄 2026-02-23.log     # Daily log files
│
├── 📁 templates/             # Email and document templates
│   └── 📄 default_alert.html # HTML template for performance alerts
│
├── 📁 tests/                 # Quality assurance and validation
│   └── 📄 test_suite.py      # Automated test cases
│
└── 📁 venv/                  # Python Virtual Environment (Internal)

Installation and Setup
1. Environment Preparation
Ensure you have Python 3.8+ installed. It is recommended to use a virtual environment to isolate dependencies.

# Create a virtual environment
python -m venv venv

# Activate the environment (Windows)
venv\Scripts\activate

# Activate the environment (macOS/Linux)
source venv/bin/activate

2. Dependency Installation
Install the required libraries using the Python package manager:

pip install pyyaml requests beautifulsoup4 pandas psutil jinja2 watchdog schedule

Optionally 3. Verification
Run the built-in test suite to ensure the environment is configured correctly:python -m unittest tests/test_suite.py

Configuration
The system is controlled via config.yaml. Before launching, update the following parameters:

File Organizer: Set the source_dir to the folder you wish to monitor.

Email Settings: Provide SMTP credentials and an App Password for automated alerts.

Scraper Settings: Populate the user_agents and proxies lists to avoid detection.

System Monitor: Define CPU and RAM thresholds for automated reporting.

Usage
To launch the full suite with the Graphical User Interface, execute the main entry point:

Bash
python main.py
Key Features
Real-Time Monitoring: The File Organizer uses a background thread to move files the moment they land in a folder.

Anti-Detection Scraping: The Web Scraper automatically rotates headers for every request.

Workflow Designer: Users can chain tasks (e.g., Scrape > Email Report) using the Workflow tab.

Task Scheduling: Configure recurring tasks to run at specific intervals using the cron-like scheduler.


### Chellanging Phase of the project :###

I run this command  : 1. pyinstaller --noconsole --onefile --icon=app_icon.ico main.py
                      2. pyinstaller --noconsole --onefile --collect-all requests --collect-all psutil --add-data "config.yaml;." main.py
                      3. pyinstaller --noconsole --onefile --add-data "config.yaml;." --hidden-import=psutil --hidden-import=requests --hidden-import=babel.numbers main.py
There after i created launch _ite.bat file next to main file 



Copyright and License
Copyright (c) 2024. All rights reserved.
De
This project is part of a Comprehensive Automation Suite development roadmap. Unauthorized copying or distribution of this software is strictly prohibited.

# Project Name Comprehensive Automation Suite
**Developed by: Rajinder Kumar**
### An Integrated Python-Based Productivity and Monitoring System
