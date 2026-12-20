#7day-3

#edades
age = [22, 19, 24, 25, 26, 24, 25, 24]
agec = set(age)

print('longitud de lista', len(age))
print('longitud de set', len(agec))

"""la diferncia entre cadena, lista, tupla y conjunto es que la cadena es una frase
la lista un conjunto de datos, alterables, la tupla es un conjunto de datos, inmutables
y un conjunto es un grupo de datos mutables y que no se repiten"""

#cadena a set

cadena = "Soy profesor, me gusta motivar y enseñar a las personas."
print(cadena)
cadenaL = set(cadena.split())
print(cadenaL)
print('la frase tienes', len(cadenaL), 'palabras unicas')