#11day-12

#pares e impares en un rango
def pares_e_impares(rango):
    impares = 0
    pares = 0
    for a in range(rango):
        if a % 2 == 0:
            pares += 1
        elif a % 2 != 0:
            impares += 1
    return f'pares {pares} impares {impares}'

print(pares_e_impares(100))