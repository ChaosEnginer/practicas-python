#12day-7

#desordenar listas
def desorden(lista):
    import random
    random.shuffle(lista)
    return lista

print(desorden([1, 2, 3, 4]))