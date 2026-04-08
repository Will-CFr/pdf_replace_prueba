import os
import pandas as pd
import re

ruta = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PLANOS_APROBADOS\Almacenados"

output_folder = os.path.join(ruta, "ORDENADOS")
os.makedirs(output_folder, exist_ok=True)

data = []

for archivo in os.listdir(ruta):
    if archivo.endswith(".pdf"):
        
        # Buscar piso
        piso = re.search(r"PLANTA (.*?)_SECTOR", archivo)
        piso = piso.group(1) if piso else None
        
        # Buscar sector
        sector = re.search(r"SECTOR (\d+)", archivo)
        sector = sector.group(1) if sector else None
        
        # Disciplina (AA, VF, etc.)
        match = re.search(r"-(AA|VF)-", archivo)
        disciplina = match.group(1) if match else None
        
        data.append([archivo, piso, sector, disciplina])

df = pd.DataFrame(data, columns=["Archivo", "Piso", "Sector", "Disciplina"])

# Guardar resultado
#df.to_excel("planos_ordenados.xlsx", index=False)

# Guardar en carpeta ORDENADOS
output_path = os.path.join(output_folder, "planos_ordenados.xlsx")
df.to_excel(output_path, index=False)

print(f"Archivo guardado en: {output_path}")