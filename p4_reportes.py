import pandas as pd

ventas = pd.read_csv("ventas.csv")

ventas["Cliente_norm"] = ventas["Cliente"].astype(str).str.strip().str.lower()
ventas["Producto_norm"] = ventas["Producto"].astype(str).str.strip().str.lower()

ciudades = ["CiudadA", "CiudadB", "CiudadC", "CiudadA", "CiudadB"]
categorias = ["Regular", "Premium", "Regular", "Premium", "Regular"]

ventas["Ciudad"] = (ciudades * ((len(ventas) // len(ciudades)) + 1))[:len(ventas)]
ventas["Categoria_Cliente"] = (categorias * ((len(ventas) // len(categorias)) + 1))[:len(ventas)]

agrupado = ventas.groupby(
    ["Cliente", "Producto", "Ciudad", "Categoria_Cliente"]
).agg(
    Total_Suma=("Total", "sum"),
    Precio_Promedio=("PrecioUnitario", "mean"),
    Cantidad_Compras=("Producto", "count")
).reset_index()

agrupado = agrupado.sort_values(by=["Ciudad", "Total_Suma"], ascending=[True, False])

agrupado.to_csv("reporte_multinivel.csv", index=False)

ciudad_mayor_volumen = ventas.groupby("Ciudad")["Total"].sum().idxmax()
cliente_variedad_productos = ventas.groupby("Cliente")["Producto"].nunique().idxmax()

print("REPORTE MULTINIVEL")
print(f"Ciudad con mayor volumen total: {ciudad_mayor_volumen}")
print(f"Cliente con mayor variedad de productos: {cliente_variedad_productos}")
print("\nArchivo 'reporte_multinivel.csv' generado correctamente.")
