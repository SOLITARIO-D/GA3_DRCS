# DRCS

edad = int(input('Ingresa tu edad: '))

print('Los años que hasta el momento son')
for i  in range(edad + 1) :
    if i == 1:
        print(i , ' año')
    else:
        print(str(i), ' años' )
        i += 1