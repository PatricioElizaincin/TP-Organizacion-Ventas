
# 1. Abrir el archivo CSV que creamos antes
with open('datos/ventas.csv', 'r') as f:
    lineas = f.readlines()

# 2. Variables para acumular los resultados
total_recaudado = 0
conteo_productos = {}

# 3. Procesar los datos (saltamos la primera línea que es el encabezado)
for linea in lineas[1:]:
    datos = linea.strip().split(',')

    # Extraemos los campos (producto es la posición 2, cantidad la 3, precio la 4)
    producto = datos[2]
    cantidad = int(datos[3])
    precio = int(datos[4])

    # Calculamos el total
    total_recaudado += (cantidad * precio)

    # Contamos cantidades por producto
    if producto in conteo_productos:
        conteo_productos[producto] += cantidad
    else:
        conteo_productos[producto] = cantidad

# 4. Ver cuál es el más vendido
max_cant = 0
ganador = ""
for p in conteo_productos:
    if conteo_productos[p] > max_cant:
        max_cant = conteo_productos[p]
        ganador = p

# 5. Imprimir el informe
print("------------------------------")
print("INFORME DE GESTIÓN DE VENTAS")
print("------------------------------")
print(f"Ventas totales: ${total_recaudado}")
print(f"Producto más vendido: {ganador} ({conteo_productos[ganador]} unidades)")
print("------------------------------")
# Script revisado y modificado a modo de ejemplo de colaboracion
