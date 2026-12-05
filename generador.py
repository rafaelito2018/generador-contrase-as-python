import random
import string

print("=== GENERADOR DE CONTRASENAS ===")
longitud = int(input("Ingrese longitud de contrasena: "))

caracteres = string.ascii_letters + string.digits
contrasena = ""

for i in range(longitud):
    nuevo = random.choice(caracteres)
    contrasena = contrasena + nuevo

print("Su contrasena generada es:", contrasena)
