def es_palindromo(texto):
    # Convertimos a texto por si el usuario ingresa un número
    texto = str(texto).lower()
    # Quitamos espacios para frases
    texto = texto.replace(" ", "")
    # Comparamos el texto original con su versión invertida
    return texto == texto[::-1]

print(es_palindromo("Radar"))              # True
print(es_palindromo("Python"))             # False
print(es_palindromo(12321))                # True
print(es_palindromo("anita lava la tina")) # True

