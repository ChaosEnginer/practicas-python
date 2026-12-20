#7day-2

#metodos entre conjuntos
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}

print(A)
print(B)

#concatecacion
C = A.union(B)
print('union de A y B', C)

#interseccion
print('interseccion de A y B', A.intersection(B))

# A subconjunto de B
print('es A subconjunto de B', A.issubset(B))

# A y B son conjuntos distintos
print('A y B son disconjuntos', A.isdisjoint(B))

#Combinar A y B  y viceversa
print(A.union(B))
print(B.union(A))

#diferencia simetrica entre A y B
print(A.symmetric_difference(B))

#eliminar un conjunto
del A
print(A)