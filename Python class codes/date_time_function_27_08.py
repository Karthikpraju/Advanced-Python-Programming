from datetime import datetime

current = datetime.now()
print("--------- attendnace data tracker ---------")
print("current date and time: ", current)
print("day: ", current.day)
print("month: ", current.month)
print("year: ", current.year)
print("date: ", current.date())
print("time: ", current.time())

current = datetime.now()

print("Date: ", current.strftime("%d-%m-%Y"))
print("Date: ", current.strftime("%H-%M-%S"))