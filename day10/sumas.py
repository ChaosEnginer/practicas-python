#10day-5

#sumar numero de 1-100
suma = 0
sumaP = 0
sumaI = 0

for number in range(101):
    suma += number
    if number % 2 == 0:
        sumaP += number
    if number % 2 != 0:
        sumaI += number
else:
    print(suma)
    print(sumaP)
    print(sumaI)