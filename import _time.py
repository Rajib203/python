import time
Time=time.localtime()
currentTime=time.strftime("%H:%M:%S",Time)
print(currentTime)


import datetime
current_time=datetime.datetime.now()
print("the arttributes are now() are: ")
print("year:",current_time.year)
print("month:",current_time.month)
print("day:",current_time.day)
print("hour:",current_time.hour)
print("min:",current_time.minute)
print("sec:",current_time.second)
print("microsecond:",current_time.microsecond) 