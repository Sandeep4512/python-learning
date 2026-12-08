import psutil
print(psutil.cpu_times())

print(psutil.cpu_percent(interval=3))
print(dir(psutil))
# print(psutil.subprocess.__doc__)
