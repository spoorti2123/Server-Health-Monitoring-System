import psutil
from datetime import datetime

print("SERVER MONITORING SYSTEM")
print("Time:", datetime.now())

cpu = psutil.cpu_percent(interval=1)
memory = psutil.virtual_memory()
disk = psutil.disk_usage('/')

print("CPU Usage:", cpu, "%")
print("Memory Usage:", memory.percent, "%")
print("Disk Usage:", disk.percent, "%")

if cpu > 80:
    print("WARNING: High CPU usage")
else:
    print("CPU Status: Normal")

if memory.percent > 80:
    print("WARNING: High Memory usage")
else:
    print("Memory Status: Normal")