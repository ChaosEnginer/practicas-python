#18day-6

#limpiar y biscar palabras en codigo

def medir_palabras(txt):
    import re
    cant = {}
    
    txt2 = re.sub('\\.', '', txt)
    list_txt = re.split('\\s', txt2)

    for a in list_txt:
        if a in cant:
            cant[a] += 1
        else:
            cant[a] = 1
    return sorted(cant.items(), key= lambda par: par[1], reverse = True)

paragraph = '''I love teaching. If you do not love teaching what else can you love. I love Python if you do not love something which can give you all the capabilities to develop an application what else can you love.'''

texto = medir_palabras(paragraph)
print(texto)