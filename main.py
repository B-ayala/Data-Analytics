import pandas as pd

ventas_df = pd.read_csv('ventas.csv')
marketing_df = pd.read_csv('marketing.csv')

print("=== Primeras filas del dataset de ventas ===")
print(ventas_df.head(), "\n")

print("=== Primeras filas del dataset de marketing ===")
print(marketing_df.head(), "\n")

# 2) Script básico - Cálculo de ventas mensuales
precio_unitario = 1500  # ejemplo
cantidad_vendida = 120
ventas_mensuales = precio_unitario * cantidad_vendida