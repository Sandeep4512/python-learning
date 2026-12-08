cpu = int(input("enter the cpu")) 
if cpu > 50:
    print("CPU is overload")
elif cpu < 20 and cpu >= 10:
    print("Send Alert ")
else:
    print(" CPU is normal working")

