#16day-1

#fecha actual
from datetime import datetime

now = datetime.now()
print(now)

time = now.strftime('%A %d/%B/%Y, %I%p/%M/%S')
print(time)