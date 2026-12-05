cantidad = int(input("Cantidad de números: "))
listaNumeros = []

for i in range(cantidad):
    numero = int(input())
    listaNumeros.append(numero)

mayor = listaNumeros[0]
menor = listaNumeros[0]

for numero in listaNumeros:
    if numero > mayor:
        mayor = numero
    if numero < menor:
        menor = numero

print("Mayor:", mayor)
print("Menor:", menor)