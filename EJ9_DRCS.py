# DRCS

import pyfiglet

titulo = pyfiglet.figlet_format("DENILSSON")
print(titulo)

password = input('Introduzca contraseña: ')
verificación = input('Introduce la contraseña: ')

while password != verificación:
    verificación = input('Introduce la contraseña: ')
print('Contraseña Correcta')