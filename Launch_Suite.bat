@echo off
title Automation Suite - Setup and Launch
echo 🤖 INITIALIZING AUTOMATION SUITE SETUP...

:: 1. Create missing data directories if they don't exist
if not exist "data" mkdir data
if not exist "data\watch_folder" mkdir data\watch_folder
if not exist "data\organise_folder" mkdir data\organise_folder
echo  Data directories verified.

:: 2. Check for Virtual Environment
if not exist "venv" (
    echo  Virtual Environment not found. Creating one...
    python -m venv venv
    call venv\Scripts\activate
    echo Installing dependencies from requirements.txt...
    pip install -r requirements.txt
) else (
    call venv\Scripts\activate
)

:: 3. Run the Application
echo 🚀 Launching Comprehensive Automation Suite...
python main.py
pause