#19day-3

#eliminar archivos
import os

if os.path.exists('./files/example3.txt'):
    os.remove('./files/example3.txt')
else:
    print('no existe')