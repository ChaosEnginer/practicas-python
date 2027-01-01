#18day-5

#verificar correos

def validar_correos(correo):
    import re
    patron = r'[\w.+-]+@(?:gmail|hotmail|microsoft)\.com'
    return re.fullmatch(patron, correo, re.I) is not None 

print(validar_correos('josemanuel@gmail.com'))