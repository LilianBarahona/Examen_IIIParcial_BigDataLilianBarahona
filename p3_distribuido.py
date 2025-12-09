import pandas as pd

# ====== 1. Configuración ======
archivo_ventas = "ventas.csv"
chunk_size = 1000  # tamaño de cada chunk

# Diccionario para acumular ventas por producto
ventas_por_producto = {}

# Variables para acumulaciones globales
total_final_global = 0
max_chunk_total = 0
max_chunk_num = 0
chunk_counter = 0

# ====== 2. Procesamiento por chunks ======
for chunk in pd.read_csv(archivo_ventas, chunksize=chunk_size):
    chunk_counter += 1
    
    # Asegurar columnas numéricas
    chunk["Cantidad"] = pd.to_numeric(chunk["Cantidad"], errors="coerce").fillna(0)
    chunk["PrecioUnitario"] = pd.to_numeric(chunk["PrecioUnitario"], errors="coerce").fillna(0)
    chunk["Total"] = pd.to_numeric(chunk["Total"], errors="coerce").fillna(0)
    
    # Calcular Subtotal
    chunk["Subtotal"] = chunk["Cantidad"] * chunk["PrecioUnitario"]
    
    # Calcular Impuesto según Total
    def calcular_impuesto(total):
        if total < 5000:
            return total * 0.10
        elif 5000 <= total <= 20000:
            return total * 0.15
        else:
            return total * 0.18
    
    chunk["Impuesto"] = chunk["Total"].apply(calcular_impuesto)
    
    # Total final del chunk (Total + Impuesto)
    chunk["Total_Final"] = chunk["Total"] + chunk["Impuesto"]
    chunk_total = chunk["Total_Final"].sum()
    
    # Actualizar acumulaciones globales
    total_final_global += chunk_total
    if chunk_total > max_chunk_total:
        max_chunk_total = chunk_total
        max_chunk_num = chunk_counter
    
    # Acumular ventas por producto
    for producto, total in zip(chunk["Producto"], chunk["Total"]):
        if producto not in ventas_por_producto:
            ventas_por_producto[producto] = 0
        ventas_por_producto[producto] += total

# ====== 3. Reporte final ======
print("===== REPORTE FINAL =====")
print(f"Total Final Global: {total_final_global:.2f}")

# Top 5 productos más vendidos
top_5_productos = sorted(ventas_por_producto.items(), key=lambda x: x[1], reverse=True)[:5]
print("\nTop 5 productos más vendidos:")
for prod, total in top_5_productos:
    print(f"{prod}: {total:.2f}")

print(f"\nChunk con mayor contribución en ventas: Chunk #{max_chunk_num} (Total: {max_chunk_total:.2f})")
