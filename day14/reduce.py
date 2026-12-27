#14day-5

#reducir listas
import functools

def sum(a, b):
    return a + b

#numeros
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

suma = functools.reduce(sum, numbers)
print(suma)

#cadenas
countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']

sumc = functools.reduce(sum, countries)
print(sumc)