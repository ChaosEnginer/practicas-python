#8day-4

#poner notas

nota = int(input('ingrese la nota 0-100 '))

if nota <= 100 and nota >= 80:
    print('A')
elif nota < 80 and nota >= 70:
    print('B')
elif nota < 70 and nota >=  60:
    print('C')
elif nota < 60 and nota >= 50:
    print('D')
elif nota < 50 and nota >= 0:
    print('F')
else:
    print('nota invalida')