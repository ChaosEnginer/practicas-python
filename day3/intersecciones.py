#3day-3

#pendiente1 e intersecciones

Y1 = 2 * (0) - 2
X1 = 2 / 2

interseccionY = [0 , Y1]
interseccionX = [X1 , 0]

pendiente1 = ((interseccionY[1] - interseccionX[1]) / (interseccionY[0] - interseccionX[0]))

print('interseccionY', interseccionY)
print('interseccionX', interseccionX)

print('pendiente', pendiente1)

#pendiente2 y distancia euclidiana

interseccionX2 = [2 , 2]
interseccionY2 = [6 , 10]

pendiente2 = ((interseccionY2[1] - interseccionX2[1]) / (interseccionY2[0] - interseccionX2[0]))

D_euclidiana = [interseccionX2[0] - interseccionY2[0], interseccionX2[1] - interseccionY2[1]]

print('pendiente2', pendiente2, 'distancia euclidiana', D_euclidiana)

#comparacion de pendientes

print(pendiente1 == pendiente2)
print(pendiente1 is pendiente2)

