cantidad = int(input("Cantidad de números: "))
listaOriginal = []

for i in range(cantidad):
    numero = int(input())
    listaOriginal.append(numero)

listaSinRepetidos = []
for numero in listaOriginal:
    if numero not in listaSinRepetidos:
        listaSinRepetidos.append(numero)

print("Lista sin elementos repetidos:")
for numero in listaSinRepetidos:
    print(numero)