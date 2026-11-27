import time  # WE IMPORT VTIME FUNCTION FROM TIME MODULE


my_time = int(input("Enter the time in seconds: ")) #WE  TELL THE USER TO ENTER TIME IN SECONDS

for x in range(0, my_time):

    time.sleep(1)  # WE TELL TIME TO SLEEP FOR 1 SECOND
    print(x)
print("TIME'S UP") # AFTER THE ENTERED SECONDS, THIS GETS PRINTED