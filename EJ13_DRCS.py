# DRCS
import pyfiglet
from colorama import init, Fore, Back, Style
titulo = pyfiglet.figlet_format("DENILSSON")

init()

print(Fore.YELLOW + titulo + Style.RESET_ALL)

print(Fore.WHITE + "Texto en color rojo")

while True:
    frase = input("Introduce algo: ")
    if frase == "salir":
        break
    print(frase)