#11day-7

#invertir listas

def reverse(lis):
    lis2 = []
    for a in lis[::-1]:
        lis2.append(a)
    return lis2

print(reverse([1,2,3,4,5]))