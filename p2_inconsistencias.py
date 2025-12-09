import pandas as pd

ventas = pd.read_csv('ventas.csv')
ventas.columns = ventas.columns.str.strip()

for col in ['Cantidad', 'PrecioUnitario', 'Total']:
    ventas[col] = pd.to_numeric(ventas[col], errors='coerce')

ventas['Subtotal'] = ventas['Cantidad'] * ventas['PrecioUnitario']

ventas['Error_Relativo'] = abs((ventas['Total'] - ventas['Subtotal']) / ventas['Total']) * 100

ventas['Inconsistente'] = ventas['Error_Relativo'] > 5
inconsistencias = ventas[ventas['Inconsistente']]

inconsistencias.to_csv('inconsistencias.csv', index=False)

total_inconsistentes = inconsistencias.shape[0]
promedio_error = ventas['Error_Relativo'].mean()

if not inconsistencias.empty:
    producto_counts = inconsistencias['Producto'].value_counts()
    producto_mas = producto_counts.index[0]
    cantidad_mas = producto_counts.iloc[0]
else:
    producto_mas = "Ninguno"
    cantidad_mas = 0

print(f"Total de registros inconsistentes: {total_inconsistentes}")
print(f"Promedio del error relativo: {promedio_error:.2f}%")
print(f"Producto con más inconsistencias: {producto_mas} ({cantidad_mas} registros)")