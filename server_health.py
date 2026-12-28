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
memory= psuttil.virrtual_memory()
prin("Memorry Usagge:", memory.percent,"%")

print("Health check completed")
