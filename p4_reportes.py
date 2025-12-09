import pandas as pd

ventas = pd.read_csv('ventas.csv')
clientes = pd.read_csv('clientes.csv')

print(f"Ventas shape: {ventas.shape}")
print(f"Clientes shape: {clientes.shape}")

print("\nPrimeras filas de ventas:")
print(ventas.head())
print("\nPrimeras filas de clientes:")
print(clientes.head())

ventas.columns = ventas.columns.str.strip()
clientes.columns = clientes.columns.str.strip()

for col in ['Cantidad', 'PrecioUnitario', 'Total']:
    ventas[col] = pd.to_numeric(ventas[col], errors='coerce')
    ventas[col] = ventas[col].fillna(ventas[col].mean())

print(f"\nClientes únicos en ventas: {ventas['Cliente'].nunique()}")
print(f"Clientes únicos en tabla clientes: {clientes['Cliente'].nunique()}")

clientes_ventas = set(ventas['Cliente'].unique())
clientes_catalogo = set(clientes['Cliente'].unique())
coincidencias = clientes_ventas.intersection(clientes_catalogo)
print(f"Coincidencias entre clientes: {len(coincidencias)}")

ventas['Cliente'] = ventas['Cliente'].astype(str).str.strip()
clientes['Cliente'] = clientes['Cliente'].astype(str).str.strip()

ventas_cliente = pd.merge(ventas, clientes, on='Cliente', how='left')
print(f"\nVentas_cliente shape después del merge: {ventas_cliente.shape}")

print(f"Valores únicos en Ciudad: {ventas_cliente['Ciudad'].nunique()}")
print(f"Ciudad tiene nulos: {ventas_cliente['Ciudad'].isnull().sum()}")

if not ventas_cliente.empty and 'Ciudad' in ventas_cliente.columns and not ventas_cliente['Ciudad'].isnull().all():
    reporte = ventas_cliente.groupby(['Ciudad', 'Cliente', 'Categoria_Cliente', 'Producto']).agg({
        'Total': ['sum', 'count'],
        'PrecioUnitario': 'mean'
    }).reset_index()

    reporte.columns = ['Ciudad', 'Cliente', 'Categoria_Cliente', 'Producto', 
                      'Total_Suma', 'Cantidad_Compras', 'PrecioUnitario_Promedio']

    reporte = reporte.sort_values(['Ciudad', 'Total_Suma'], ascending=[True, False])
    reporte.to_csv('reporte_multinivel.csv', index=False)
    print(f"\nReporte guardado con {len(reporte)} filas")

    ciudad_volumen = ventas_cliente.groupby('Ciudad')['Total'].sum()
    if not ciudad_volumen.empty:
        ciudad_max = ciudad_volumen.idxmax()
        volumen_max = ciudad_volumen.max()
        print(f"Ciudad con mayor volumen total: {ciudad_max} (${volumen_max:,.2f})")
    else:
        print("No hay datos de ciudad para calcular volumen")
    variedad_cliente = ventas_cliente.groupby('Cliente')['Producto'].nunique()
    if not variedad_cliente.empty:
        cliente_max = variedad_cliente.idxmax()
        max_variedad = variedad_cliente.max()
        print(f"Cliente con mayor variedad de productos: {cliente_max} ({max_variedad} productos)")
    else:
        print("No hay datos para calcular variedad de productos")
else:
    print("No se pudo generar el reporte: datos insuficientes o columna Ciudad faltante")