#5day-2

#listas-2
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
print(ages)

ages.sort()
print(ages)

edad_min = ages[0]
edad_max = ages[-1]
print('min:', edad_min, 'max', edad_max)

ages.insert(0, edad_min)
ages.append(edad_max)

print(ages)

cant = len(ages)
print(cant)

mediana = (ages[cant // 2] + ages[cant // 2 - 1]) / 2
print(mediana)

total = sum(ages)
cant_ages = len(ages)
print(total)
promedio = total / cant_ages
print(promedio)

rango = edad_max - edad_min
print(rango)

print(abs(edad_max - promedio), abs(edad_min - promedio))