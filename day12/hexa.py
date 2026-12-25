#12day-4

#devolver colores hexadecimales
def list_hexa():
    import random
    import string
    
    hexa = []
    cant = int(input('ingrese la cantidad de colores hexadecimals '))
    lis = string.digits + string.ascii_lowercase[:6]
    
    for a in range(cant+1):
        hexa.append('#' + ''.join(random.choices(lis, k=6)))
    return hexa

print(list_hexa())

