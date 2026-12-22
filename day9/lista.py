#8day-6

#ver si un objeto esta en la lista

fruits = ['banana', 'orange', 'mango', 'lemon']
fruit = input('ingrese un fruta ')

if fruit in fruits:
    print('la fruta ya esta en la lista')
else:
    fruits.append(fruit)
    print(fruits)