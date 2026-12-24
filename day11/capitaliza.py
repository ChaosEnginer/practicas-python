#11day-8

#devolevr lista con items en mayusculas
def capitalize(lis):
    lis2 = []
    
    for a in lis:
        lis2.append(a.upper())
    return lis2

print(capitalize(['red', 'blue', 'yellow']))