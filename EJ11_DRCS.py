# DRCS

import pyfiglet

titulo = pyfiglet.figlet_format("DENILSSON")
print(titulo)

word = input("Introduce una palabra: ")
for i in range(len(word)-1, -1, -1):
    print(word[i])