#12day-5

#devolver colores hexadecimales
def list_rgb():
    import random
    
    rgb = []
    cant = int(input('ingrese la cantidad de colores hexadecimals '))
    
    for a in range(cant+1):
        rgb.append(f'{random.randint(1, 255)},{random.randint(1, 255)},{random.randint(1, 255)}')
    return rgb

print(list_rgb())