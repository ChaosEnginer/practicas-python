#8day-2

#comparacion de edad
mi_edad = int(input('ingrese su edad '))
tu_edad = int(input('ingrese la edad de su compañero '))

if mi_edad > tu_edad:
    if mi_edad - tu_edad == 1:
        print(f'tienes {mi_edad - tu_edad} año mas que tu compañero')
    else:
        print(f'tienes {mi_edad - tu_edad} años mas que tu compañero')
elif mi_edad < tu_edad:
    if tu_edad - mi_edad == 1:
        print(f'su acompañante tiene {tu_edad - mi_edad} año mas que usted')
    else:
        print(f'su acompañante tiene {tu_edad - mi_edad} años mas que usted')
else:
    print('tienen la misma edad')