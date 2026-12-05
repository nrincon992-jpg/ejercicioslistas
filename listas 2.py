cantidad = int(input("Cantidad de calificaciones: "))
calificaciones = []

for i in range(cantidad):
    nota = float(input())
    calificaciones.append(nota)

suma = 0
for nota in calificaciones:
    suma = suma + nota

promedio = suma / cantidad
print("Promedio:", round(promedio, 2))