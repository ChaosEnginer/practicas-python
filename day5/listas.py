#5day-1

#listas

lista = []

print(type(lista))

lista =[ 1, 2, 3, 4, 5 ]

print(len(lista))

print('primer elemento', lista[0], 'medio', lista[2], 'ultimo', lista[4])

mixed_data_types = ['Jose', 17, 1.76, 'soltero', 'Colombia']

it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']
print(it_companies)

cant_em = len(it_companies)
print(cant_em)

print('primer empresa', it_companies[0])
print('empresa del medio', it_companies[cant_em // 2])
print('ultima empresa', it_companies[cant_em - 1])

it_companies.append('Meta')
print(it_companies)

it_companies.insert(4 , 'openai')
print(it_companies)

it_companies[0] = 'anthropic'
print(it_companies)

it_companies2 = ' #'.join(it_companies)
print(it_companies2)

print('anthropic' in it_companies)

it_companies.sort()
print(it_companies)

it_companies.reverse()
print(it_companies)

cant_em = len(it_companies)
print(it_companies [0:3])
print(it_companies [-3:])
print(it_companies[1:cant_em - 1])

del it_companies[0]
print(it_companies)

del it_companies[1:cant_em-2]
print(it_companies)

del it_companies[-1]
print(it_companies)

del it_companies[0:]
print(it_companies)


front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node','Express', 'MongoDB']

Full_stack =front_end + back_end
print(Full_stack)

Full_stack.insert(5, 'python')
Full_stack.insert(5, 'sql')
print(Full_stack)