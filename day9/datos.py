#8day-7

#comprobacion de datos personales
person = {
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finlandia',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Calle Espacial',
        'zipcode': '02210'
    }
}

if 'skills' in person:
   a = len(person['skills']) // 2
   print(person['skills'][a])
else:
    print('no existe skills')

if 'skills' in person:
    if 'Python' in person['skills']:
        print('si sabe de python')
    else:
        print('no sabe pytho')
else:
    print('no existe skills')

if 'JavaScript' and 'React' in person['skills']:
    if 'Node' and 'MongoDB' and 'Python' in person['skills']:
        print('desarrollador full-stack')
    else:
        print('desarrollador Fronted')
elif 'Node' and 'MongoDB' and 'Python' in person['skills']:
    print('desarrollador backend')
else:
    print('titulo desconocido')

if person['is_married'] == True and person['country'] == 'Finlandia':
    print('Asabeneh Yetayeh vive en Finlandia. Está casado.')