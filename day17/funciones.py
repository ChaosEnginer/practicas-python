def top10_language(_list):
    idm = {}
    for pais in _list:
        for i in pais['languages']:
            if i in idm:
                idm[i] += 1
            else:
                idm[i] = 1
  
    idm = sorted(idm.items(), key= lambda par: par[1], reverse = True)
    return dict(idm[:10])

def top10_most_population(_list):
    paises = {}
    for pais in _list:
        paises[pais['name']] = pais['population']
    paises = sorted(paises.items(), key= lambda par: par[1], reverse = True)
    return dict(paises[:10])