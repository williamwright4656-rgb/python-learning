import psutil
import platform
from datetime import datetime

print("=== William's Linux Dashboard ===")
print(f"Time: {datetime.now()}")
print(f"System: {platform.system()} {platform.release()}")
print(f"CPU Usage: {psutil.cpu_percent(interval=1)}%")
print(f"RAM Usage: {psutil.virtual_memory().percent}%")
print(f"Disk Usage: {psutil.disk_usage('/').percent}%")
print(f"Boot Time: {datetime.fromtimestamp(psutil.boot_time())}")