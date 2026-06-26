import pandas as pd

# 1. CARGAR EL DATASET (Usamos read_csv porque está separado por comas)
df = pd.read_csv('Day1/data_cruda.csv')

print("--- DATOS ORIGINALES ---")
print(df)
print("\n" + "="*50 + "\n")

# =====================================================================
# EMPIEZA TU TRABAJO DE LIMPIEZA
# =====================================================================

# Pauta 1: Eliminar transacciones duplicadas que inflan ingresos (Fila 1001)
# Pista: df = df.drop_duplicates()
df = df.drop_duplicates(subset=['transaction_id'])

# Pauta 2: Filtrar y dejar SOLO las transacciones con status "Completed"
# Pista: df = df[df['status'] == '...']

df = df[df['status'] == 'Completed']

# Pauta 3: Manejar las cantidades imposibles en 'units_sold' (ej. el -2 de Cyberpunk)
# Pista: df = df[df['units_sold'] > 0]

df = df[df['units_sold'] > 0]

# Pauta 4: Limpiar valores nulos en el nombre del juego (Línea 4 tiene un espacio vacío)
# Pista: df = df.dropna(subset=['game_title'])

df = df.dropna(subset=['game_title'])

# Pauta 5: Tratar los descuentos nulos (NaN) en 'discount_applied' como 0.00
# Pista: df['discount_applied'] = df['discount_applied'].fillna(0.00)

df['discount_applied'] = df['discount_applied'].fillna(0.00)

# Pauta 6: Limpiar la columna 'price_usd' (Age of Empires dice "19.99 USD", hay que sacar el texto)
# e inmediatamente convertir toda la columna a valor numérico flotante.
# Pista: df['price_usd'] = df['price_usd'].astype(str).str.replace(' USD', '').astype(float)

df['price_usd'] = df['price_usd'].astype(str).str.replace(' USD', '').astype(float)

# Pauta 7: Calcular los ingresos netos totales por transacción

df['total_revenue'] = df['units_sold'] * df['price_usd'] * (1 - df['discount_applied'])

# Opcional: Redondear a 2 decimales para que no queden números largos feos

df['total_revenue'] = df['total_revenue'].round(2)

#Pauta 8 total general recaudado en la semana

total_revenue_semana = df['total_revenue'].sum()

# =====================================================================
# FINALIZACIÓN
# =====================================================================

print("--- DATASET LIMPIO ---")
print(df)
print(f"Los ingresos totales de la semana fueron: {total_revenue_semana}" )

# Exportar el resultado final a un nuevo archivo CSV para entregárselo a Laura
df.to_csv('Day1/data_limpia.csv', index=False)

print("\n🚀 ¡Proceso finalizado con éxito! El archivo 'data_limpia.csv' fue generado.")

