cantidad = int(input("Cantidad de elementos: "))
lista1 = []
lista2 = []

print("Lista 1:")
for i in range(cantidad):
    lista1.append(int(input()))

print("Lista 2:")
for i in range(cantidad):
    lista2.append(int(input()))

listaCombinada = lista1 + lista2

print("Lista combinada:")
for numero in listaCombinada:
    print(numero)