import pandas as pd

total_final_global = 0
ventas_por_producto = {}
contribucion_chunks = []
chunk_id = 0

for chunk in pd.read_csv('ventas.csv', chunksize=1000):
    chunk.columns = chunk.columns.str.strip()
    chunk_id += 1
    
    for col in ['Cantidad', 'PrecioUnitario', 'Total']:
        chunk[col] = pd.to_numeric(chunk[col], errors='coerce')
        chunk[col].fillna(0, inplace=True)
    
    def calcular_impuesto(total):
        if total < 5000:
            return total * 0.10
        elif total <= 20000:
            return total * 0.15
        else:
            return total * 0.18
    
    chunk['Impuesto'] = chunk['Total'].apply(calcular_impuesto)
    chunk['Total_Final'] = chunk['Total'] + chunk['Impuesto']
    total_chunk = chunk['Total_Final'].sum()
    total_final_global += total_chunk
    
    for producto, total_final in zip(chunk['Producto'], chunk['Total_Final']):
        ventas_por_producto[producto] = ventas_por_producto.get(producto, 0) + total_final
    contribucion_chunks.append({
        'chunk_id': chunk_id,
        'total_contribucion': total_chunk,
        'num_filas': chunk.shape[0]
    })

df_contribuciones = pd.DataFrame(contribucion_chunks)
chunk_max = df_contribuciones.loc[df_contribuciones['total_contribucion'].idxmax()]

top_5 = sorted(ventas_por_producto.items(), key=lambda x: x[1], reverse=True)[:5]

print(f"Total Final Global: ${total_final_global:,.2f}")
print("\nTop 5 productos más vendidos:")
for i, (producto, total) in enumerate(top_5, 1):
    print(f"  {i}. {producto}: ${total:,.2f}")

print(f"\nChunk con mayor contribución:")
print(f"  ID: {chunk_max['chunk_id']}")
print(f"  Contribución: ${chunk_max['total_contribucion']:,.2f}")