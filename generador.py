import random
import string

# Este programa genera una contraseña aleatoria
print("=== GENERADOR DE CONTRASEÑAS ===")

# Pedimos al usuario cuántos caracteres quiere
longitud = int(input("¿Cuántos caracteres quieres? "))

# Estructura condicional: verificamos que sea válido
if longitud <= 0:
    print("Error: la longitud debe ser mayor a 0")
else:
    # Juntamos letras, números y símbolos
    caracteres = string.ascii_letters + string.digits + "!@#$%"
    
    contrasena = ""
    # Estructura repetitiva: se repite según la longitud
    for i in range(longitud):
        contrasena += random.choice(caracteres)
    
    # Mostramos el resultado final
    print("Tu contraseña es:", contrasena)
