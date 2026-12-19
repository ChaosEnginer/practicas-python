#6day-1

#Tuplas

tpl_empity = ()

hermanos = ('armando', 'felipe')
print(hermanos)
hermanas = ('claudia', 'lisa')
print(hermanas)

siblings = hermanos + hermanas
print(siblings)

print(len(siblings))

siblings = list(siblings)
siblings.append('marta')
siblings.append('carlos')
family_members = tuple(siblings)
print(family_members)

print('hermanos', family_members[0:2])
print('padres', family_members[-2:])


fruits = ('manzana', 'pera', 'limon')
print(fruits)
vegetables = ('lechuga', 'betabel')
print(vegetables)
animal = ('carne', 'leche')
print(animal)

food_stuff_tp = fruits + vegetables + animal

food_stuff_tp_list = list(food_stuff_tp) 
print(food_stuff_tp_list)

print(food_stuff_tp_list[2:5])

print(food_stuff_tp_list[0:3])
print(food_stuff_tp_list[-3:])

del food_stuff_tp

nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')

print(nordic_countries)
print('esta estonia', 'estonia' in nordic_countries)
print('esta icelad', 'Iceland' in nordic_countries)