#menu de restaurante DOÑA ROSITA
print("Bienvenido al restaurante DOÑA ROSITA")
# [nombre del producto, categoria, precio base, aplicar 15% de descuento, precio final si el precio base es mayor a 10000 y mantener precio base si no cumple las condiciones]

menu = [
    "almuerzo cooriente 20000",
    "almuerzo especial 40000",
    "almuerzo vegetariano 60000",
    "cazuela de mariscos 80000",
    "sopas 10000",
    "postres 15000",
    "bebidas 10000"
] 
categorias= ["almuerzo", "cazuela", "sopas", "postres", "bebidas"]
print("Nuestro menu es el siguiente:")
precio_base=[int(producto.split()[-1]) for producto in menu]
for i, producto in enumerate(menu):
    print(producto)
    #calcular el predcio final con descuento aplicado si cumple las condiciones de precio base mayor a 10000
    if precio_base[i] > 10000:
        precio_final = precio_base[i]
    else:
        precio_final = precio_base[i] * 0.85

# mostrar cada producto con su precio base y el precio final con el descuento aplicado
print("\nPrecios con descuento aplicado:")  
for i, producto in enumerate(menu):
    if precio_base[i] > 10000:
        print(f"{producto} - Precio base: {precio_base[i]} - Precio final: {precio_base[i]}")
    else:
        precio_final = precio_base[i] * 0.85  # Aplicar 15% de descuento
        print(f"{producto} - Precio base: {precio_base[i]} - Precio final: {precio_final}")