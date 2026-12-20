#7day-1

#sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
print('it_companies tiene', len(it_companies), ' empresas' )

it_companies.add('Twitter')
print(it_companies)

it_companies.update(['OpenAI', 'Anthropic'])
print(it_companies)

it_companies.remove('Google')
print(it_companies)

it_companies.discard('IBM')
print(it_companies)
#la diferencia entre remove() y discard() es que si no existe un objeto discard no devuelve error