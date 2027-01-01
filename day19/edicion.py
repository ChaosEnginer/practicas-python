#19day-2

#actualizar y escribir

with open('./files/example2.txt', 'a') as f:
    f.write('\neste texto es nuevo')

with open('./files/example3.txt', 'w') as f:
    f.write('archivo nuevo')
