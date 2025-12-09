import pandas as pd
import numpy as np
import os
import re

def limpiar_nombre(texto):
    texto = str(texto)
    texto = texto.replace('"', '').replace("'", "")
    texto = re.sub(r'[<>:"/\\|?*]', '', texto)
    texto = re.sub(r'\s+', ' ', texto)
    texto = texto.strip()
    return texto

def exportacion_segmentada():
    print("=== PROBLEMA 5 - Exportación segmentada ===\n")
    
    print("1. Cargando datos...")
    ventas = pd.read_csv('ventas.csv')
    ventas.columns = ventas.columns.str.strip()
    for col in ['Cantidad', 'PrecioUnitario', 'Total']:
        ventas[col] = pd.to_numeric(ventas[col], errors='coerce')
        ventas[col].fillna(0, inplace=True)
    directorio_base = 'salidas'
    if not os.path.exists(directorio_base):
        os.makedirs(directorio_base)
    
    resumen_global = []
    print("2. Exportando datos segmentados por producto...")
    productos = ventas['Producto'].unique()
    
    for producto in productos:
        producto_limpio = limpiar_nombre(producto)
        nombre_carpeta = f"Producto={producto_limpio}"
        ruta_carpeta = os.path.join(directorio_base, nombre_carpeta)
        
        if not os.path.exists(ruta_carpeta):
            os.makedirs(ruta_carpeta)
        ventas_producto = ventas[ventas['Producto'] == producto].copy()
        
        if not ventas_producto.empty:
            ruta_csv = os.path.join(ruta_carpeta, f'ventas_{producto_limpio}.csv')
            ventas_producto.to_csv(ruta_csv, index=False)
            total_ventas = ventas_producto['Total'].sum()
            cantidad_registros = ventas_producto.shape[0]
            precio_promedio = ventas_producto['PrecioUnitario'].mean()
            cantidad_total = ventas_producto['Cantidad'].sum()
            ruta_resumen = os.path.join(ruta_carpeta, 'resumen.txt')
            with open(ruta_resumen, 'w', encoding='utf-8') as f:
                f.write(f"RESUMEN DE VENTAS - {producto}\n")
                f.write("=" * 50 + "\n\n")
                f.write(f"Producto: {producto}\n")
                f.write(f"Total de ventas: ${total_ventas:,.2f}\n")
                f.write(f"Cantidad de registros: {cantidad_registros}\n")
                f.write(f"Precio unitario promedio: ${precio_promedio:,.2f}\n")
                f.write(f"Cantidad total vendida: {cantidad_total}\n")
                f.write(f"Fecha de primer venta: {ventas_producto['Fecha'].min()}\n")
                f.write(f"Fecha de última venta: {ventas_producto['Fecha'].max()}\n")
            
            resumen_global.append({
                'Producto': producto,
                'Producto_Limpio': producto_limpio,
                'Total_Ventas': total_ventas,
                'Cantidad_Registros': cantidad_registros,
                'Precio_Promedio': precio_promedio,
                'Cantidad_Total': cantidad_total,
                'Carpeta': nombre_carpeta
            })
            
            print(f"  ✓ {producto}: {cantidad_registros} registros")
    
    print("3. Exportando resumen global...")
    df_resumen_global = pd.DataFrame(resumen_global)
    df_resumen_global = df_resumen_global.sort_values('Total_Ventas', ascending=False)
    ruta_resumen_global = os.path.join(directorio_base, 'resumen_global.csv')
    df_resumen_global.to_csv(ruta_resumen_global, index=False)
    ruta_metadata = os.path.join(directorio_base, 'metadata.txt')
    with open(ruta_metadata, 'w', encoding='utf-8') as f:
        f.write("METADATOS DE EXPORTACIÓN\n")
        f.write("=" * 50 + "\n\n")
        f.write(f"Fecha de exportación: {pd.Timestamp.now()}\n")
        f.write(f"Total de productos: {len(productos)}\n")
        f.write(f"Total de carpetas creadas: {len(resumen_global)}\n")
        f.write(f"Total de registros procesados: {ventas.shape[0]}\n")
        f.write(f"Total general de ventas: ${ventas['Total'].sum():,.2f}\n\n")
        f.write("Productos exportados:\n")
        for item in resumen_global:
            f.write(f"  - {item['Producto']} (${item['Total_Ventas']:,.2f})\n")

    print("\n=== RESUMEN DE EXPORTACIÓN ===")
    print(f"Total de productos procesados: {len(resumen_global)}")
    print(f"Carpeta base: '{directorio_base}'")
    print(f"Resumen global exportado: '{ruta_resumen_global}'")
    
    print("\nTop 5 productos por ventas totales:")
    for i, row in df_resumen_global.head(5).iterrows():
        print(f"  {i+1}. {row['Producto']}: ${row['Total_Ventas']:,.2f}")
    return df_resumen_global

if __name__ == "__main__":
    df_resumen = exportacion_segmentada()