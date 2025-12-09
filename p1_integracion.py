import pandas as pd

ventas = pd.read_csv("ventas.csv")
clientes = pd.read_csv("clientes.csv")
productos = pd.read_csv("productos.csv")

ventas["Cliente_norm"] = ventas["Cliente"].astype(str).str.strip().str.lower()
ventas["Producto_norm"] = ventas["Producto"].astype(str).str.strip().str.lower()
clientes["Cliente_norm"] = clientes["Cliente"].astype(str).str.strip().str.lower()
productos["Producto_norm"] = productos["Producto"].astype(str).str.strip().str.lower()

for col in ["Cantidad", "PrecioUnitario", "Total"]:
    ventas[col] = pd.to_numeric(ventas[col], errors="coerce")
    mean_val = ventas[col].mean()
    ventas[col] = ventas[col].fillna(mean_val)

registros_iniciales = len(ventas)

ventas = ventas[ventas["Producto_norm"].isin(productos["Producto_norm"])]
ventas = ventas[ventas["Cliente_norm"].isin(clientes["Cliente_norm"])]

rechazadas_producto = registros_iniciales - len(ventas)

ventas = ventas.merge(clientes[["Cliente_norm", "Ciudad", "Categoria_Cliente"]], on="Cliente_norm", how="left")
ventas = ventas.merge(productos[["Producto_norm", "Categoria_Producto", "Impuesto"]], on="Producto_norm", how="left")

print(f"Registros iniciales: {registros_iniciales}")
print(f"Registros rechazados por producto inexistente: {rechazadas_producto}")
print(f"Registros finales: {len(ventas)}")
print("\nPrimeras 10 filas del DataFrame final:")
print(ventas.head(10))
