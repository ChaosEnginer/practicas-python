#11day-3

#sumar multiples numeros

def add_all(*n):
    total = 0
    for num in n:
        total += num
    return total

print(add_all(1, 3, 5, 6, 7))