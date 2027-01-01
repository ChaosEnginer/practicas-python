#19day-1

#lectura de archivos .txt
with open('./files/example.txt') as f:
    f1 = f.read()
    f.seek(0)
    
    f2 = f.read(10)
    f.seek(0)
    
    f3 = f.readline()
    f.seek(0)

    f4 = f.read().splitlines()

print(f1, type(f1))
print(f2, type(f2))
print(f3, type(f3))
print(f4, type(f4))