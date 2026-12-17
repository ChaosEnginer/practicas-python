#4day-2

#Metodos en cadena

Company = 'Coding For All'

print(Company)
print(len(Company))

Company = Company.upper()
print(Company)

Company = Company.lower()
print(Company)

Company = Company.capitalize()
print(Company)

Company = Company.title()
print(Company)

Company = Company.swapcase()
print(Company)
Company = Company.swapcase()#arreglar la frase

Frist_Word = Company[0:6]
print(Frist_Word)

print(Company.find('Coding'))
print(Company.index('Coding')) #lo mismo que el anterior pero acepta parametros de inicio y fin
print(Company.rindex('Coding')) #exactamente igual a index pero lee al revez

Cambio = Company.replace('Coding', 'Python')
print(Cambio)

Cambio2= Cambio.replace('All', 'Everyone')
print(Cambio2)

Separacion = Company.split()
print(Separacion)

Comapnis = 'Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon'
Comapnis_separado = Comapnis.split(',')
print(Comapnis)
print(Comapnis_separado)

Frist_char = Company[0]
Last_char = Company[-1]
print(Frist_char)
print(Last_char)
print(Company[10])

print('{}.{}.{}'.format(Cambio2[0], Cambio2[7], Cambio2[11]))
print('{}.{}.{}'.format(Company[0], Company[7], Company[11]))

print(Company.index('C'))
print(Company.index('F'))

Company2 = Company + ' People'
print(Company2)
print(Company2.rfind('i'))

frase = 'You cannot end a sentence with because because because is a conjunction'
print(frase.index('because'))
print(frase.rindex('because'))
frase2 = frase.replace('because', '')
print(frase2)

print(Company.startswith('Coding'))
print(Company.endswith('Coding'))

company3 = '   Coding For All      '
print(company3)
print(company3.strip(' '))

print('30DaysOfPython'.isidentifier())
print('thirty_days_of_python'.isidentifier())

lista = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print(' '.join(lista))

linea = 'I am enjoying this challenge.\nI just wonder what is next.'
print(linea)

print('Name\tAge\tCountry\tCity')
print('Asabeneh\t250\tFinland\tHelsinki')

radius = 10
area = 3.14 * radius ** 2

print('The area of a circle wirh radius {} is {} meters square'.format(radius, area))

a = 8
b = 6

print (f'{a} + {b} = {a + b}')
print (f'{a} - {b} = {a - b}')
print (f'{a} * {b} = {a * b}')
print (f'{a} / {b} = {a / b}')
print (f'{a} % {b} = {a % b}')
print (f'{a} // {b} = {a // b}')
print (f'{a} ** {b} = {a ** b}')