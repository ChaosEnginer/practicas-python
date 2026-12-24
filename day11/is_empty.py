#11dat-14

#verificar si un argumento esta vacio
def is_empty(arg):
    if not arg:
        return True
    else:
        return False

print(is_empty(''))
print(is_empty('q'))