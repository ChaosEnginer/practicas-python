#11day-5

#encontrar estacion del year

def Season(mes):
    mes = mes.upper()
    
    if mes in ['SEPTIEMBRE', 'OCTUBRE', 'NOVIEMBRE']:
        return 'otono'

    elif mes in ['DICIEMBRE', 'ENERO', 'FEBRERO']:
        return 'invierno'

    elif mes in ['MARZO', 'ABRIL', 'MAYO']:
        return 'primavera'

    elif mes in ['JUNIO', 'JULIO', 'AGOSTO']:
        return 'verano'

    else:
        return 'Fecha invalida'

print(Season(input('ingrese un mes')))