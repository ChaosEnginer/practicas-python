#11day-13

#factorial de un numero
def factorial(num):
    lisf = []
    num = int(num + 1)
    fact = 1
    for a in range(num):
        lisf.append(a)
    lisf.remove(0)
    for a in lisf:
        fact *= a
    return fact

print(factorial(10))