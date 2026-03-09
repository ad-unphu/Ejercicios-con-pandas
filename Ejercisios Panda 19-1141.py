import pandas as pd

datos = {
    'Nombre': ['Ana', 'Luis', 'Marta', 'Pedro'],
    'Edad': [23, 30, 25, 27],
    'Ciudad': ['Madrid', 'Barcelona', 'Valencia', 'Sevilla'],
    'Puntaje': [85, 90, 78, 92]
}

df = pd.DataFrame(datos)

print("--- DataFrame Original ---")
print(df)

df_mayores_25 = df[df['Edad'] > 25]

print("\n--- Personas mayores de 25 años ---")
print(df_mayores_25)

edad_media = df['Edad'].mean()
edad_max = df['Edad'].max()
edad_min = df['Edad'].min()
puntaje_medio = df['Puntaje'].mean()

print("\n--- Estadísticas Básicas ---")
print(f"Edad media: {edad_media}")
print(f"Edad máxima: {edad_max}")
print(f"Edad mínima: {edad_min}")
print(f"Puntaje medio: {puntaje_medio}")

df['Aprobado'] = df['Puntaje'].apply(lambda x: 'Sí' if x >= 80 else 'No')

print("\n--- DataFrame con columna 'Aprobado' ---")
print(df)

nombre_archivo = 'data-estudiantes.csv'
df.to_csv(nombre_archivo, index=False)
print(f"\nArchivo '{nombre_archivo}' guardado exitosamente.")

df_cargado = pd.read_csv(nombre_archivo)

print("\n--- Contenido del archivo CSV cargado ---")
print(df_cargado)

#Alvin De Los Santos
#19-1141