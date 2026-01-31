import psutil
import platform

USB_PREFIXES = ("/media", "/mnt", "/run/media")

def get_usb_mounts():
    mounts = []
    system = platform.system()

    for p in psutil.disk_partitions(all=False):
        if system == "Windows":
            if "removable" in p.opts.lower():
                mounts.append(p.mountpoint)
        else:
            if p.mountpoint.startswith(USB_PREFIXES):
                mounts.append(p.mountpoint)

    return mounts

def get_removable_drives():
    return get_usb_mounts()

def is_usb_path(path):
    if not path:
        return False

    for mount in get_usb_mounts():
        if path.startswith(mount):
            return True

    return False

