import datetime
import time
from datetime import date, timedelta

# Get the current date and time
now = datetime.datetime.now()
print(now)

#=========================================================

#Get today dae
today = datetime.date.today()
print(today)

#=========================================================

#Get current_time

Current_time = datetime.datetime.now().time()
print(Current_time)

#=========================================================

#Create specific date

my_date = datetime.date(2026, 10, 15)
print(my_date)

#=========================================================

#Create specific time

my_time = datetime.time(6, 20, 20)
print(my_time)

#=========================================================

#format date and tiem using strftime() method

now = datetime.datetime.now()
print(now.strftime("%d-%m-%Y"))
print(now.strftime("%H-%M-%S"))
print(now.strftime("%d/%m/%Y/%I:%M:%p"))

#=========================================================

#Convert a string into a date using strptime() Method

date_string = "15-10-2026"

result = datetime.datetime.strptime(date_string, "%d-%m-%Y")
print(result)
print(result.year)
print(result.month)
print(result.day)


#=========================================================
#Remember:
    #=> strftime() — date/time to string.
    #=> strptime() — string to date/time.
#=========================================================

today = date.today()
tomorrow = today + timedelta(days=1)
yesterday = today - timedelta(days=1)

print("Today :", today)
print("Tomorrow :", tomorrow)
print("yesterday :", yesterday)

#=========================================================
# Time Module
#=========================================================

print("start")
time.sleep(3)
print("stop")

#=========================================================

timestamp = time.time()
print(timestamp)
#This returns the number of seconds since the Unix epoch (January 1, 1970, UTC).
#Get the current timestamp

print(time.strftime("%H:%M:%S"))

#Measure execution time

start = time.perf_counter()
total = sum(range(1_000_000))

end = time.perf_counter()

print("Execution time :", end - start, "seconds")









