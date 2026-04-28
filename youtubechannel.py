import time
import os

# Loading
for i in range(1, 101):
    print(f"\rLoading... {i}%", end="")
    time.sleep(0.05)

print("\nDone!")

# Open YouTube app
os.system('am start -a android.intent.action.VIEW -d "https://youtube.com/@indique-c2u"')
