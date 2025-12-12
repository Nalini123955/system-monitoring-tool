import psutil
import time
from datetime import datetime


# Threshold values
CPU_THRESHOLD = 70
RAM_THRESHOLD = 75
DISK_THRESHOLD = 80

# Log function
def log(message):
    with open("system_log.txt", "a") as f:
        f.write(f"{datetime.now()} - {message}\n")

# Infinite monitoring loop
while True:
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    log(f"CPU: {cpu}%, RAM: {ram}%, DISK: {disk}%")

    if cpu > CPU_THRESHOLD:
        log("ALERT: CPU usage high!")

    if ram > RAM_THRESHOLD:
        log("ALERT: RAM usage high!")

    if disk > DISK_THRESHOLD:
        log("ALERT: Disk usage high!")

    time.sleep(3)
