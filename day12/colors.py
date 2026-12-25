#12day-6

#devolver colores hexadecimales
def list_colors(tipe, cant):
    import random
    import string

    tipe2 =  tipe.upper()
    list_colors = []
    lis = string.digits + string.ascii_lowercase[:6]

    if tipe2 == 'RGB':
        for a in range(cant+1):
            list_colors.append(f'{random.randint(1, 255)},{random.randint(1, 255)},{random.randint(1, 255)}')
        return list_colors
    elif tipe2 == 'HEXA':
        for a in range(cant+1):
            list_colors.append('#' + ''.join(random.choices(lis, k=6)))
        return list_colors
    else:
        return 'tipo inavlido'

    
print(list_colors('rgb', 5))
print(list_colors('hexa', 5))
print(list_colors('rgba', 5))