#12day-3

#codigo rgb
def rgb():
    import random
    rgb = f'{random.randint(1, 255)},{random.randint(1, 255)},{random.randint(1, 255)}'
    return rgb

print(rgb())