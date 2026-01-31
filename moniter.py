import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from datetime import datetime

from src.hasher import compute_hash
from src.detector import is_sensitive,analyze_event
from src.database import log_event
from src.config import HASH_ALGO
from src.email_alert import send_email_alert
from src.usb_detector import is_usb_path

from watchdog.events import FileSystemEventHandler
from src.usb_detector import is_usb_path

class FileEventHandler(FileSystemEventHandler):

    def on_created(self, event):
        if event.is_directory:
            return

        src = event.src_path

        if is_usb_path(src):
            print("[CRITICAL ALERT] File copied to USB device")
            print(f"        File: {src}")

    def on_any_event(self, event):
        if event.is_directory:
            return

        timestamp = datetime.utcnow().isoformat()
        src = event.src_path
        dest = getattr(event, "dest_path", None)

        hash_before = compute_hash(src, HASH_ALGO)
        time.sleep(0.1)
        hash_after = compute_hash(dest or src, HASH_ALGO)

        sensitive = int(is_sensitive(src))
        alert = analyze_event(src, dest)

        log_event((
            timestamp,
            event.event_type,
            src,
            dest,
            sensitive,
            hash_before,
            hash_after,
            alert
        ))

        if alert:
            print(f"[CRITICAL ALERT] {alert}")

            email_body = f"""
        CRITICAL SECURITY ALERT

        Time      : {timestamp}
        Event     : {event.event_type}
        Source    : {src}
        Destination: {dest}

        Alert     : {alert}
        """

            send_email_alert(
                subject="🚨 Critical File Transfer Alert",
                body=email_body
            )

