#python based a normal digital clock:
##importing time
import time
##running loop:
while True:
    #defining current time
    current_time = time.strftime("%H:%M:%S")
    print(current_time,end = "\r")
#final step
    time.sleep(1)
