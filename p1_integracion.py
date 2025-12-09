import pandas as pd

# 1. Leer archivos CSV
ventas = pd.read_csv('ventas.csv')
clientes = pd.read_csv('clientes.csv')
productos = pd.read_csv('productos.csv')

ventas.columns = ventas.columns.str.strip()

productos_validos = productos['Producto'].dropna().unique()
ventas_original = ventas.shape[0]
ventas = ventas[ventas['Producto'].isin(productos_validos)]
filas_rechazadas_producto = ventas_original - ventas.shape[0]

clientes_validos = clientes['Cliente'].dropna().unique()
ventas = ventas[ventas['Cliente'].isin(clientes_validos)]
filas_rechazadas_cliente = ventas_original - filas_rechazadas_producto - ventas.shape[0]

for col in ['Cantidad', 'PrecioUnitario', 'Total']:
    ventas[col] = pd.to_numeric(ventas[col], errors='coerce')
    promedio = ventas[col].mean()
    ventas[col].fillna(promedio, inplace=True)

ventas_integrado = pd.merge(ventas, clientes, left_on='Cliente', right_on='Cliente', how='left')
ventas_integrado = pd.merge(ventas_integrado, productos, left_on='Producto', right_on='Producto', how='left')

print(f"Filas originales en ventas: {ventas_original}")
print(f"Filas rechazadas por producto: {filas_rechazadas_producto}")
print(f"Filas rechazadas por cliente: {filas_rechazadas_cliente}")
print(f"Filas finales después de integración: {ventas_integrado.shape[0]}")

print(ventas_integrado.head(10))