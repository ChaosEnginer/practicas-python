#11day-10

#agergar items con funcion
def agg(lis, item):
    lis.remove(item)
    return lis

print(agg([1, 2, 3, 4], 4))