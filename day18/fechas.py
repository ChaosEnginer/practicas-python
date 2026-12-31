#18day-2

#fechas
import re

fechas = r'\b[0-9]{2}-[0-9]{2}-[0-9]{4}\b'

def fecha(cadena):
    return re.findall(fechas, cadena)

texto = """
Válidas: 01-01-2000, 15-08-2003, 30-12-2026, 31-10-1999, 29-02-2024, 09-05-1987
Imposibles: 31-02-2026, 29-02-2025, 31-04-2026
Fuera de rango: 00-10-2020, 32-01-2021, 12-13-2022, 99-99-9999
Mal formato: 5-3-2024, 15/08/2003, 2026-12-30, 15-08-03
Pegadas: 115-08-2003, 15-08-20034, fecha15-08-2003
"""
print(fecha(texto))