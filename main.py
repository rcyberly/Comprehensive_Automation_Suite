import tkinter as tk
from gui.app import AutomationSuiteApp
import os
import sys
import traceback

def startup():
    """
    Initializes the system environment and anchors the GUI.
    """
    # 1. Force the working directory to the project root
    # Ensures relative paths for 'data/' and 'logs/' are consistent across systems
    current_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(current_dir)
    
    # 2. Register folders for module injection
    # This specifically prevents the 'module not found' errors for your new packages
    if current_dir not in sys.path:
        sys.path.append(current_dir)

    print("--- 🤖 BOOT SEQUENCE INITIATED ---")
    
    # 3. Create the root window
    root = tk.Tk()
    
    # 4. Apply management's required professional title
    root.title("COMPREHENSIVE AUTOMATION SUITE")
    
    # 5. Initialize the App
    try:
        # Pass root to your colorful app.py dashboard
        app = AutomationSuiteApp(root)
        print("SUCCESS: Core Engine and UI linked.")
    except Exception as e:
        print(f"FATAL ERROR DURING BOOT: {e}")
        traceback.print_exc()
        return

    # 6. THE ANCHOR: Start the main loop
    # This prevents the window from closing when background module loading completes
    print("SUCCESS: System anchored. Awaiting commands.")
    root.mainloop()

if __name__ == "__main__":
    startup()