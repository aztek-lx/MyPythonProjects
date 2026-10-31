import datetime as dt
import time

# user birthday details
print('=== 🎂 Welcome to the Birthday Tracker! 🎂 ===')
print()

year = int(input('What year were you born? (e.g., 1998)\n'))
month = int(input('What month were you born in? (Enter 1 to 12)\n'))
day = int(input('What day of the month was it?\n'))

date_birth = dt.datetime(year, month, day)

weekday_names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
weekday_num = date_birth.weekday()

print()
print('Fun Fact: You came into this world on a ...', weekday_names[weekday_num] + '!')
print()

# calculating next b-day
current_time = dt.datetime.now()
thisyear = current_time.year
thisyear_bday = dt.datetime(thisyear, month, day)

if thisyear_bday > current_time:
    next_bday = thisyear_bday
else:
    next_bday = dt.datetime(thisyear + 1, month, day)
    
print('Mark your calendar! Your upcoming birthday is on ...', next_bday)
print()

weekday_num = next_bday.weekday()
print('Get ready to party on a:', weekday_names[weekday_num])

print()
print()

# live clock countdown
input('Hit the enter key  whenever you are ready to launch the countdown!')

while next_bday > current_time:
    current_time = dt.datetime.now()
    dd = next_bday - current_time
    
    days_left = dd.days
    total_seconds_left = dd.seconds

    # converting sec to hrs and mins
    total_mins_left, seconds_left = divmod(total_seconds_left, 60)
    hrs_left, minutes_left = divmod(total_mins_left, 60)

    print('Countdown:', days_left, 'days,', hrs_left, 'hours,', minutes_left, 'minutes, and', seconds_left, 'seconds remaining!', end='\r')

    time.sleep(1)

print('\n Woohoo! Happy Birthday!')
