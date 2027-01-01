#19day-4

#funcion para leer archivos
def lectura(drc):
    with open(drc) as f:
        lect = f.read()
        lectl = lect.split()
    return(f'el archivo tiene {len(lectl)} palabras')

print(lectura('./files/example.txt'))