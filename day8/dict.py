#8day-1

#diccionarios
Dog = {
    'name': 'toby',
    'color': 'gris',
    'breed': 'Snauzer',
    'legs': 'cortas',
    'age': 16,
}
print(Dog)

student = {
    'frist_name': 'Jose',
    'last_name': 'Diaz',
    'gender': 'Masculino',
    'age': 17,
    'marital_status': 'soltero',
    'skills': ['python', 'bahs', 'mats'],
    'country': 'Colombia',
    'city': 'Bogota',
    'address': {
        'calle': 4,
        '#': 76,
    }
}
print(student)

#pruebas con student
print('student tiene', len(student), 'claves')
print(student['skills'], type(student['skills']))
student['skills'].append('Html')
student['skills'].append('javascript')
print(student['skills'])

#ver llaves y valores
keys = student.keys()
print(keys)

values = student.values()
print(values)

#diccionario a lista de tuplas
print(student.items())

#eliminar elementos y diccionario
del student['address']
print(student.keys())

del Dog
print(Dog)

