# DRCS

n = int(input('Ingrese un número: '))

if n < 0:
    print('Error numero fuera de Rango')
else:
    print('Los numeros pares del 1 al ', n)
    contador = 1
    while contador <= n:
        print(contador, ",")
        contador += 2