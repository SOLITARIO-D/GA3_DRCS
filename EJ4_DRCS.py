# DRCS

num = int(input('Ingrese un número: '))

if num < 0:
    print('Error numero fuera de Rango')
else:
    print('Los cuenta regresiva del ',num,' al 0')
    while num >= 0:
        print(num)
        num -= 1
