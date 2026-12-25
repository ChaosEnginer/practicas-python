#13day-1

#filtrrar numeros 
numbers = [-4, -3, -2, -1, 0, 2, 4, 6]

negatives = [i for i in numbers if i <= 0]
print(negatives)

#aplanar lista
list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

lst = [n for row in list_of_lists for n in row ]
print(lst)

#lista de tuplas
lista = [(i, 1, i ** 1, i ** 2, i ** 3, i ** 4, i ** 5) for i in range(11)]
print(lista)

#tuplas a lista
countries = [[('Finlandia', 'Helsinki')], [('Suecia', 'Estocolmo')], [('Noruega', 'Oslo')]]

pla = [list(x) for n2 in countries for x in n2]
print(pla)

#diccionario
countries2 = [[('Finlandia', 'Helsinki')], [('Suecia', 'Estocolmo')], [('Noruega', 'Oslo')]]

dic = [[{'pais': a, 'ciudad' : b} for a,b in grupo] for grupo in countries2]

print(dic)

#cadenas
names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]

cad = [str(a + b)for group in names for a,b in group]
print(cad)