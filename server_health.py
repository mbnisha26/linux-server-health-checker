import platform
import psutil

print("===== SERVER HEALTH CHECKER =====")

#Get operating system information
os_name= platform.system()
print("Operation System:", os_name)

#Check CPU usage
cpu_usage= psutil.cpu_percent(interval=1)
print("CPU usage :", cpu_usage, "%")

#Check memoy usae
memory= psutil.virtual_memory()
print("Memory Usage:", memory.percent,"%")
# Check disk usage
disk_usage= psutil.disk_usage('/')

#check disk usage
disk= psutil.disk_usage('/')

print ("Disk usage:", disk.percent, "%")

print("Health check completed")

disk= psutil.disk_usage('/')
print("Disk Usage:", disk.percent, "%")

#Server health alerts
print("\n===== HEALTH STATUS =====")

if cpu_usage> 80:
    print ("WARNING: High CPU usage!")

else:
    print("CPU status: HEALTHY")

if memory.percent>80:
    print("WARNING: High memory usgage!")
else:
    print("Memory status: HEALTHY")

if disk.percent>80:
    print("WARNING: High disk usage!")
else:
    print("Disk Status: Healthy")

print("=== Health Check Completed ===")
