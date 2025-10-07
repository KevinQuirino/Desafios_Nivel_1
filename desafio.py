def eliminar_duplicados_orden(array):
    resultado = []
    for elemento in array:
        if elemento not in resultado:
            resultado.append(elemento)
    return resultado

print("Manteniendo orden:", eliminar_duplicados_orden([1, 2, 2, 3, 4, 4, 5]))
