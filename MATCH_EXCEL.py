import pandas as pd
import os

# =========================
# RUTAS
# =========================
excel_path_base = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PLANOS_APROBADOS\Almacenados\ORDENADOS\planos_ordenados.xlsx"
sheet_name = "Sheet1"

excel_path_registro = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC16-FC-ARRANQUE\ARR_FC.xlsx"
sheet_name_2 = "FC"

# =========================
# CREAR CARPETA COMBINADOS
# =========================
carpeta_registro = os.path.dirname(excel_path_registro)

nombre_salida = "COMBINADOS"
output_folder = os.path.join(carpeta_registro, nombre_salida)
os.makedirs(output_folder, exist_ok=True)

print(f"📁 Carpeta lista: {output_folder}")

# =========================
# LEER EXCELS
# =========================
df_base = pd.read_excel(excel_path_base, sheet_name=sheet_name)
df_registro = pd.read_excel(excel_path_registro, sheet_name=sheet_name_2)

# =========================
# LIMPIAR PISO
# =========================
df_registro["PISO_LIMPIO"] = df_registro["PISO"].astype(str).str.split("/").str[0].str.strip()

# =========================
# HACER MATCH
# =========================
df_merge = df_registro.merge(
    df_base,
    left_on="PISO_LIMPIO",
    right_on="PISO",
    how="left"
)

# =========================
# GUARDAR RESULTADO EN NUEVO ARCHIVO
# =========================
output_excel = os.path.join(output_folder, "resultado_match.xlsx")

with pd.ExcelWriter(output_excel, engine="openpyxl") as writer:
    df_merge.to_excel(writer, sheet_name="RESULTADO_MATCH", index=False)

print("✅ Proceso completo")
print(f"📄 Archivo generado: {output_excel}")