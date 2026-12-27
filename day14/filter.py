#14day-3

#filtrar paisesb con land
countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']

land = list(filter(lambda n: 'land' in n, countries))
print(land)

#filtrar paises con 6 letras
six = list(filter(lambda n: len(n) == 6, countries))
print(six)

#filtrar paises con 6 o mas letras
sixM = list(filter(lambda n: len(n) >= 6, countries))
print(sixM)

#filtrar paises que empiezen por la E

inE = list(filter(lambda n: n.startswith('E'), countries))
print(inE)