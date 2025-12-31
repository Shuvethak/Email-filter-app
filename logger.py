from datetime import datetime
import os

# Use absolute path to avoid Task Scheduler issues
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE_DIR, "email_cleanup.log")

def log_action(sender, subject, action):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {action} | {sender} | {subject}\n"
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line)
