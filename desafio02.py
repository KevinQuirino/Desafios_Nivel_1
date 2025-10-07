# --- PROGRAMA 1: Máximo y mínimo sin usar max() ni min() ---
def encontrar_maximo(lista):
    if not lista:
        return None
    maximo = lista[0]
    for num in lista:
        if num > maximo:
            maximo = num
    return maximo

def encontrar_minimo(lista):
    if not lista:
        return None
    minimo = lista[0]
    for num in lista:
        if num < minimo:
            minimo = num
    return minimo

# --- PROGRAMA 2: Longitud de cadena sin usar len() ---
def longitud(cadena):
    contador = 0
    for _ in cadena:
        contador += 1
    return contador

# --- PRUEBAS ---
numeros = [3, 7, 2, 9, 5]
print("Máximo:", encontrar_maximo(numeros))
print("Mínimo:", encontrar_minimo(numeros))
print("Longitud de 'Python':", longitud("Python"))
print("Longitud de 'Hola mundo':", longitud("Hola mundo"))
print("Longitud de '':", longitud(""))
