import os
import time

second = 0
minute = 0
hour = 0


while True:
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"{hour:02}:{minute:02}:{second:02}")
    time.sleep(1)
    second += 1
    if second == 60:
        second = 0
        minute += 1
        if minute == 60:
            minute = 0
            hour += 1
            if hour == 24:
                hour = 0
