#10day-3

#tabla de multiplicacion
for number in range(11):
    print(f'{number} x {number} = {number * number}')

#Recorrer numeros pares e impares
for number in range (101):
    if number % 2 == 0:
        print(number)

for number in range (101):
    if number % 2 != 0:
        print(number)