#11day-11

#sumar numeros en un rango
def sum(rangue):
    total = 0
    for a in range(rangue):
        total += a
    return total

print(sum(100))

#sumar numeros en un rango si son pares
def sumP(rangue):
    total = 0
    for a in range(rangue):
        if a % 2 == 0:
            total += a
    return total

print(sumP(100))

#sumar numeros en un rango si son impares
def sumI(rangue):
    total = 0
    for a in range(rangue):
        if a % 2 != 0:
            total += a
    return total

print(sumI(100))