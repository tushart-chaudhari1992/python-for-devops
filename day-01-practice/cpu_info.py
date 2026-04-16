#Take CPU threshold from user and if CPU usage is more than threshold then send mail to user
import psutil

def system_health_check():

        THRESHOLD = input (f"Hey, User kindly tell me the THRESHOLD CPU usage for your system: ")
        if THRESHOLD.isdigit():
            THRE_SHOLD = float(THRESHOLD)
            present_cpu = psutil.cpu_percent(interval=1)
            if present_cpu > THRE_SHOLD:
                print(f"System Health is at Risk as CPU utilization is above {THRE_SHOLD}%: {present_cpu}")
            else:
                print(f"System Health is Fine. CPU: {present_cpu}")
            print(f"Disk utilization os system is {psutil.disk_usage('C:').percent}%")
            print(f"Memory Utilization os system is {psutil.virtual_memory().percent}%")
        else:
            print(f"{THRESHOLD} is not valid value, kindly enter integer or float")


system_health_check()

