#14day-4

#encadenar iteradores
nums = [1, 3, 4, 6, 7, 9, 10, 12]

square_pares = list(map(lambda n: n **2, filter(lambda n: n %2 == 0, nums)))
print(square_pares)