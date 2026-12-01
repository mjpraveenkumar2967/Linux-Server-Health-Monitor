import psutil
import platform
from datetime import datetime


def get_system_info():
    return {
        "hostname": platform.node(),
        "os": platform.system(),
        "os_release": platform.release(),
        "timestamp": datetime.now().isoformat()
    }


def get_cpu_usage():
    return psutil.cpu_percent(interval=1)


def get_memory_usage():
    memory = psutil.virtual_memory()
    return {
        "total_gb": round(memory.total / (1024 ** 3), 2),
        "used_gb": round(memory.used / (1024 ** 3), 2),
        "available_gb": round(memory.available / (1024 ** 3), 2),
        "percent": memory.percent
    }


def get_disk_usage():
    disk = psutil.disk_usage("/")
    return {
        "total_gb": round(disk.total / (1024 ** 3), 2),
        "used_gb": round(disk.used / (1024 ** 3), 2),
        "free_gb": round(disk.free / (1024 ** 3), 2),
        "percent": disk.percent
    }


def get_network_stats():
    network = psutil.net_io_counters()
    return {
        "bytes_sent": network.bytes_sent,
        "bytes_received": network.bytes_recv
    }


def get_health_report():
    return {
        "system": get_system_info(),
        "cpu_usage": get_cpu_usage(),
        "memory": get_memory_usage(),
        "disk": get_disk_usage(),
        "network": get_network_stats()
    }
