cantidad = int(input("Cantidad de números: "))
listaNumeros = []

for i in range(cantidad):
    numero = int(input())
    listaNumeros.append(numero)

for i in range(len(listaNumeros)):
    for j in range(len(listaNumeros) - 1):
        if listaNumeros[j] > listaNumeros[j + 1]:
            auxiliar = listaNumeros[j]
            listaNumeros[j] = listaNumeros[j + 1]
            listaNumeros[j + 1] = auxiliar

print("Lista ordenada:")
for numero in listaNumeros:
    print(numero)