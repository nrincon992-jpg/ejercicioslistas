cantidad = int(input("Cantidad de números: "))
listaNumeros = []

for i in range(cantidad):
    listaNumeros.append(int(input()))

# Ordenamos de menor a mayor
for i in range(len(listaNumeros)):
    for j in range(len(listaNumeros) - 1):
        if listaNumeros[j] > listaNumeros[j + 1]:
            auxiliar = listaNumeros[j]
            listaNumeros[j] = listaNumeros[j + 1]
            listaNumeros[j + 1] = auxiliar

unicos = []
for numero in listaNumeros:
    if numero not in unicos:
        unicos.append(numero)

print("El segundo número mayor es:", unicos[-2])