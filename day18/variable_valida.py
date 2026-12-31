#18day-3

#variables validas
import re

inicio = r'[a-zA-Z_]'
variable = r'[a-zA-Z0-9_]*'
patron = inicio + variable

def variables(cadena):
    return re.fullmatch(patron, cadena) is not None

print(variables('1xd'))