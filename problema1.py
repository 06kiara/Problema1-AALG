import random

# -----------------------------------------
# Crear matriz NxN con números aleatorios
# -----------------------------------------
def crear_matriz(n):
    matriz = []

    for i in range(n):
        fila = []
        for j in range(n):
            fila.append(random.randint(99, 999))
        matriz.append(fila)

    return matriz


# -----------------------------------------
# Mostrar matriz en forma cuadrada
# -----------------------------------------
def mostrar_matriz(matriz):
    print("\nMATRIZ GENERADA:\n")

    for fila in matriz:
        for elemento in fila:
            print(elemento, end="\t")
        print()


# -----------------------------------------
# Divide y vencerás para contar múltiplos
# -----------------------------------------
def contar_multiplos(lista):

    # Caso base
    if len(lista) == 1:
        if lista[0] % 5 == 0 or lista[0] % 7 == 0:
            return 1
        else:
            return 0

    # Dividir
    medio = len(lista) // 2

    izquierda = contar_multiplos(lista[:medio])
    derecha = contar_multiplos(lista[medio:])

    # Combinar resultados
    return izquierda + derecha


# -----------------------------------------
# Programa principal
# -----------------------------------------
n = int(input("Ingrese el tamaño de la matriz NxN: "))

matriz = crear_matriz(n)

mostrar_matriz(matriz)

# Convertir matriz en una sola lista
lista_total = []

for fila in matriz:
    lista_total.extend(fila)

cantidad = contar_multiplos(lista_total)

print("\nCantidad de números múltiplos de 5 o 7:", cantidad)
