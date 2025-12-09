import pandas as pd

# ====== 1. Leer archivos ======
ventas = pd.read_csv("ventas.csv")
clientes = pd.read_csv("Clientes.csv")
productos = pd.read_csv("productos.csv")

# ====== 2. Normalización para merge ======
ventas["Cliente_norm"] = ventas["Cliente"].astype(str).str.strip().str.lower()
ventas["Producto_norm"] = ventas["Producto"].astype(str).str.strip().str.lower()
clientes["Cliente_norm"] = clientes["Cliente"].astype(str).str.strip().str.lower()
productos["Producto_norm"] = productos["Producto"].astype(str).str.strip().str.lower()

# ====== 3. Corrección de tipos numéricos ======
for col in ["Cantidad", "PrecioUnitario", "Total"]:
    ventas[col] = pd.to_numeric(ventas[col], errors="coerce")
    # Rellenar valores faltantes con promedio
    if not ventas[col].isnull().all():
        ventas[col].fillna(ventas[col].mean(), inplace=True)

# ====== 4. Merge con clientes y productos ======
ventas = ventas.merge(
    clientes[["Cliente_norm", "Ciudad", "Categoria_Cliente"]],
    on="Cliente_norm", how="left"
)
ventas = ventas.merge(
    productos[["Producto_norm", "Categoria_Producto", "Impuesto"]],
    on="Producto_norm", how="left"
)

# ====== 5. Cálculo Subtotal ======
ventas["Subtotal"] = ventas["Cantidad"] * ventas["PrecioUnitario"]

# ====== 6. Cálculo Error Relativo ======
ventas["Error_Relativo"] = abs(ventas["Subtotal"] - ventas["Total"]) / ventas["Subtotal"]
ventas["Error_Relativo"] = ventas["Error_Relativo"].fillna(0)  # Evitar NaN

# ====== 7. Detectar inconsistencias (>5%) ======
ventas["Es_Inconsistencia"] = ventas["Error_Relativo"] > 0.05
inconsistencias = ventas[ventas["Es_Inconsistencia"]].copy()

# ====== 8. Exportar a CSV ======
inconsistencias.to_csv("inconsistencias.csv", index=False)

# ====== 9. Reporte ======
total_inconsistencias = len(inconsistencias)
promedio_error_relativo = inconsistencias["Error_Relativo"].mean() if total_inconsistencias > 0 else 0
if total_inconsistencias > 0:
    producto_max_inconsistencias = inconsistencias["Producto"].value_counts().idxmax()
    cantidad_max_inconsistencias = inconsistencias["Producto"].value_counts().max()
else:
    producto_max_inconsistencias = "N/A"
    cantidad_max_inconsistencias = 0

print("ANÁLISIS DE INCONSISTENCIAS")
print(f"Total de registros inconsistentes: {total_inconsistencias}")
print(f"Promedio del error relativo: {promedio_error_relativo:.4%}")
print(f"Producto con más inconsistencias: {producto_max_inconsistencias} ({cantidad_max_inconsistencias} registros)")
print("\nPrimeras 10 inconsistencias:")
print(inconsistencias[["Fecha", "Cliente", "Producto", "Cantidad", "PrecioUnitario", "Total", "Subtotal", "Error_Relativo"]].head(10))
