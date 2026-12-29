#16day-2

#fecha a cadena
from datetime import datetime

Time = '5 december 2026'

print(Time)

Time_object = datetime.strptime(Time, '%d %B %Y')
print(Time_object)