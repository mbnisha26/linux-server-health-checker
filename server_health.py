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

#check disk usage
disk= psutil.disk_usage('/')

print ("Disk usage:", disk.percent, "%")

print("Health check completed")
