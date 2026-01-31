import os

MONITORED_DIRS = [
    r"C:\Users\bashp\OneDrive\Documents",
]

SENSITIVE_PATHS = [
    r"C:\Users\bashp\OneDrive\Documents\secret",
]


# Suspicious destinations (USB / external)
SUSPICIOUS_PATH_KEYWORDS = [
    "/media",      # Linux USB
    "/mnt",
    "USB",
    "Removable"
]
EMAIL_CONFIG = {
    "smtp_server": "smtp.gmail.com",
    "smtp_port": 587,
    "from_email": "your_email@gmail.com",
    "to_email": "security_team@gmail.com",
    "app_password": "YOUR_GMAIL_APP_PASSWORD"
}
# Database file
DB_PATH = "file_events.db"

# Hash algorithm
HASH_ALGO = "sha256"
