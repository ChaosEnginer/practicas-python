#3day-5

#comparaciones entre python y dragon

L_python = len('python')
L_dragon = len('dragon')

print('dragon y python miden lo mismo ', L_dragon == L_python)

print('on esta en pyhon y dragon','on' in 'python' and 'on' in 'dragon')
print('on esta en pyhon y dragon',not 'on' in 'python' and 'on' in 'dragon')

#encontar palabra en frase
print('jargon esta en la frase: I hope this course is not full of jargon', 'jargon' in 'I hope this course is not full of jargon')

#convertir L_python a float y luego a string

L_pythonfloat = float(L_python)
L_pythonstring = str(L_pythonfloat)

print('la longitud de python es', type(L_python), L_python)
print('la longitud de python es', type(L_pythonfloat),  L_pythonfloat)
print('la longitud de python es', type(L_pythonstring), L_pythonstring)

#numero par o impar
x = 2
print('el numero es par ', x % 2 == 0)

#comprobar numeros

print('7//3 = int 2.7', 7 // 3 == int(2.7))

print('10(str) = 10',type('10') == type(10))

print('int 9.8 = 10', int(9.8) == 10)