#12day-2

#crear multiples ids
def ids():
    import random
    import string

    lis = string.ascii_letters + string.digits

    cant = int(input('cuantos ids'))
    long = int(input('que longitud'))
    for a in range(cant + 1):
        print(''.join(random.choices(lis, k=long)))

ids()
