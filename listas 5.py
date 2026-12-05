cantidad = int(input("Cantidad de palabras: "))
listaPalabras = []

for i in range(cantidad):
    palabra = input()
    listaPalabras.append(palabra)

print("Lista invertida:")

for i in range(len(listaPalabras) - 1, -1, -1):
    print(listaPalabras[i])