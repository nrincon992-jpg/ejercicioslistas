cantidad = int(input("Cantidad de números: "))
listaNumeros = []

for i in range(cantidad):
    numero = int(input())
    listaNumeros.append(numero)

pares = 0
impares = 0

for numero in listaNumeros:
    if numero % 2 == 0:
        pares = pares + 1
    else:
        impares = impares + 1

print("Pares:", pares)
print("Impares:", impares)