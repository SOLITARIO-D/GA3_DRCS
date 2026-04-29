# DRCS
import pyfiglet

titulo = pyfiglet.figlet_format("DENILSSON")
print(titulo)
inversion = float(input('¿Que cantidad desea invertir?: '))
interes = float(input('¿Cuál es el porcentaje % anual?: '))
años = int(input('¿Por cuantos años?: '))
for i in range(años):
    inversion *= 1 + interes / 100 # inversión = inversión * ( 1 + interes / 100)
    # Con cada vuelta que da va aumentando el valor.
    print("Capital tras " + str(i + 1) + " años: " + str(round(inversion, 2)))