def max_recursivo(lista, inicio, fin):
    if inicio == fin:  # caso base
        return lista[inicio]
    mitad = (inicio + fin) // 2
    max_izq = max_recursivo(lista, inicio, mitad)
    max_der = max_recursivo(lista, mitad + 1, fin)
    return max(max_izq, max_der)

# Ejemplo
lista = [5, 12, 7, 3, 18, 10]
resultado = max_recursivo(lista, 0, len(lista) - 1)
print("El valor máximo es:", resultado)

# a) Divide & Conquer: divide lista en mitades, resuelve recursivamente y combina con max().
# b) Pseudocódigo:
#    max_recursivo(lista,inicio,fin):
#        si inicio==fin → lista[inicio]
#        mitad=(inicio+fin)//2
#        izq=max_recursivo(lista,inicio,mitad)
#        der=max_recursivo(lista,mitad+1,fin)
#        return max(izq,der)
# c) Caso base: sublista de un solo elemento → ese es el máximo.