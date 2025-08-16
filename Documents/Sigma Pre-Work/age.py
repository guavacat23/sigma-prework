import datetime

current_date = datetime.datetime.now()

current_year = int(current_date.strftime("%Y"))
current_month = int(current_date.strftime("%m"))
current_day = int(current_date.strftime("%d"))

given_year = int(input("Please give a year in numerical form: "))
given_month = int(input("Please give a month in numerical form: "))
given_day = int(input("Please give a day in numerical form: "))

if (current_month, current_day) < (given_month, given_day):
    age = current_year - given_year - 1
else:
    age = current_year - given_year

print(age)
