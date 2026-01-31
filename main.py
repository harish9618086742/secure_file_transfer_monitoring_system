import time
from watchdog.observers import Observer

from src.config import MONITORED_DIRS
from src.moniter import FileEventHandler
from src.database import init_db
from src.reporter import generate_report
from src.usb_detector import get_removable_drives


def main():
    init_db()

    observer = Observer()
    handler = FileEventHandler()

    # 1️⃣ Monitor normal directories
    for directory in MONITORED_DIRS:
        observer.schedule(handler, directory, recursive=True)
        print(f"[+] Monitoring directory: {directory}")

    # 2️⃣ Monitor USB drives (MUST be before start)
    for usb in get_removable_drives():
        observer.schedule(handler, usb, recursive=True)
        print(f"[+] Monitoring USB device: {usb}")

    # 3️⃣ Start observer AFTER scheduling everything
    observer.start()
    print("[+] Secure File Transfer Monitoring Started")
    print("[+] Email alerts are ACTIVE")

    try:
        while True:
            time.sleep(5)
    except KeyboardInterrupt:
        print("\n[!] Stopping monitor...")
        observer.stop()
        generate_report()

    observer.join()


if __name__ == "__main__":
    main()
