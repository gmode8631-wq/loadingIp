import time
import socket
for i in range(1,301):
    print(f"\r\033[033mloading : {i}%\033[m " ,end="")
    time.sleep(0.05)
print("\rTermine")
s = socket.socket(socket.AF_INET ,socket.SOCK_DGRAM)
s.connect(("8.8.8.8" ,80))
ip = s.getsockname()[0]
s.close()
print(" your ip is : " ,ip)
