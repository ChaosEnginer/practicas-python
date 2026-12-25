#12day-1

#crear id



def id_user():
    import string
    import random
    id_list = string.ascii_letters + string.digits
    return "".join(random.choices(id_list, k=6))

print(id_user())
