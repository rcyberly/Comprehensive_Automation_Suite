import os

required_files = [
    "main.py",
    "config.yaml",
    "core/config_loader.py",
    "core/engine.py",
    "gui/app.py",
    "modules/web_scraper.py"
]

print("--- Project Integrity Check ---")
for file_path in required_files:
    if os.path.exists(file_path):
        print(f"✅ FOUND: {file_path}")
    else:
        print(f"❌ MISSING: {file_path}")

try:
    import psutil
    import yaml
    print("✅ LIBRARIES: Dependencies are installed.")
except ImportError as e:
    print(f"❌ LIBRARIES: Missing {e.name}. Run 'pip install -r requirements.txt'")