#8day-5

#verificar estaciones
mes = input('ingrese el mes ')
mes = mes.upper()

if mes in ['SEPTIEMBRE', 'OCTUBRE', 'NOVIEMBRE']:
    print('otono')
elif mes in ['DICIEMBRE', 'ENERO', 'FEBRERO']:
    print('invierno')
elif mes in ['MARZO', 'ABRIL', 'MAYO']:
    print('primavera')
elif mes in ['JUNIO', 'JULIO', 'AGOSTO']:
    print('verano')
else:
    print('Fecha invalida')