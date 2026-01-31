from src.config import SENSITIVE_PATHS
from src.usb_detector import get_removable_drives

def is_sensitive(path):
    return any(path.startswith(p) for p in SENSITIVE_PATHS)

def is_usb_destination(path):
    if not path:
        return False
    for drive in get_removable_drives():
        if path.startswith(drive):
            return True
    return False

def analyze_event(src, dest):
    alerts = []

    # Case 1: Sensitive file copied to USB device
    if is_sensitive(src) and is_usb_destination(dest):
        alerts.append("CRITICAL: Sensitive file copied to USB device")
    
    # Case 2: File created/modified directly on USB device
    if is_sensitive(src) and is_usb_destination(src):
        alerts.append("CRITICAL: Sensitive file created/modified on USB device")

    return "; ".join(alerts) if alerts else None
