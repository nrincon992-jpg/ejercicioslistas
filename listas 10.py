cantidad = int(input("Cantidad de productos: "))
listaCompras = []

for i in range(cantidad):
    producto = input()
    listaCompras.append(producto)

print("Lista de compras:")
for i in range(len(listaCompras)):
    print(i + 1, ". ", listaCompras[i])