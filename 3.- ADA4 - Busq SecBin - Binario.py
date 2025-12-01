# ---------------------------
# BÚSQUEDA BINARIA
# ---------------------------

def busqueda_binaria(lista, dato):
    inicio = 0
    fin = len(lista) - 1

    while inicio <= fin:
        medio = (inicio + fin) // 2

        if lista[medio] == dato:
            return medio
        elif lista[medio] < dato:
            inicio = medio + 1
        else:
            fin = medio - 1

    return -1


# Ejemplo de uso
lista = [10, 20, 30, 40, 50, 60]  # Debe estar ordenada
print("Lista:", lista)

dato = 40
resultado = busqueda_binaria(lista, dato)

print("Buscando:", dato)
print("Resultado:", resultado)
