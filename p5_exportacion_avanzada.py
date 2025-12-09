import pandas as pd

ventas = pd.read_csv("ventas.csv")

def limpiar_nombre(nombre):
    nombre = str(nombre).replace('"', '').replace("'", "")
    nombre = nombre.replace(" ", "_")
    nombre = ''.join(c for c in nombre if c.isalnum() or c == "_")
    return nombre

carpeta_salida = "salidas"

resumen_global = []

for producto, grupo in ventas.groupby("Producto"):
    nombre_producto = limpiar_nombre(producto)
    archivo_csv = f"{carpeta_salida}_Producto_{nombre_producto}.csv"
    grupo.to_csv(archivo_csv, index=False)
    
    total_ventas = grupo["Total"].sum()
    cantidad_registros = len(grupo)
    precio_promedio = grupo["PrecioUnitario"].mean()
    
    archivo_txt = f"{carpeta_salida}_Producto_{nombre_producto}_resumen.txt"
    with open(archivo_txt, "w") as f:
        f.write(f"Producto: {producto}\n")
        f.write(f"Total de ventas: {total_ventas:.2f}\n")
        f.write(f"Cantidad de registros: {cantidad_registros}\n")
        f.write(f"Precio Unitario promedio: {precio_promedio:.2f}\n")
    
    resumen_global.append({
        "Producto": producto,
        "Total_Ventas": total_ventas,
        "Cantidad_Registros": cantidad_registros,
        "Precio_Promedio": precio_promedio
    })

df_resumen_global = pd.DataFrame(resumen_global)
df_resumen_global.to_csv(f"{carpeta_salida}_resumen_global.csv", index=False)

print("Exportación segmentada completada. Archivos generados en la misma carpeta del script.")
