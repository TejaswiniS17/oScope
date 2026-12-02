
import os
import psutil


def get_cpu_usage():
    return psutil.cpu_percent(interval=0.2)


def get_ram_usage():
    return psutil.virtual_memory().percent


def get_disk_usage():
    root_path = os.path.abspath(os.sep)
    return psutil.disk_usage(root_path).percent


def get_system_info():
    return {
        "cpu": get_cpu_usage(),
        "ram": get_ram_usage(),
        "disk": get_disk_usage()
    }
