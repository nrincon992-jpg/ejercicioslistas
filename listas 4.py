cantidad = int(input("Cantidad de números: "))
listaNumeros = []

for i in range(cantidad):
    numero = int(input())
    listaNumeros.append(numero)

buscar = int(input("Número a buscar: "))
encontrado = False

for i in range(len(listaNumeros)):
    if listaNumeros[i] == buscar:
        print("El número", buscar, "se encuentra en la posición", i, ".")
        encontrado = True
        break

if not encontrado:
    print("El número no está en la lista.")