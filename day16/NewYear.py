#16day-3

#distancia de tiempo
from datetime import date

today = date.today()
New_Year = date(year=2027, month=1, day=1)

Time_left = New_Year - today
print(Time_left)

#distancia entre 1970 y hoy

Old = date(year=1970, month=1, day=1)

Time_Old = Old - today
print(Time_Old)