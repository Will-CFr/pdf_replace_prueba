import os
import pandas as pd
from pypdf import PdfReader, PdfWriter

# ===============================
# RUTAS
# ===============================

excel_path = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC06-DUCTOS\DUCTOS_DATOS.xlsx"
sheet_name = "P1_2VF"

pdf_folder = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC06-DUCTOS\PISO2-VENT"

# ===============================
# LEER EXCEL
# ===============================

df = pd.read_excel(excel_path, sheet_name=sheet_name)

# ===============================
# RECORRER FILAS
# ===============================

for index, row in df.iterrows():

    equipo = str(row["EQUIPO"]).strip()

    # buscar pdf que contenga el nombre del equipo
    for file in os.listdir(pdf_folder):
        if equipo in file and file.lower().endswith(".pdf"):

            # 👉 Ruta del archivo original
            input_pdf = os.path.join(pdf_folder, file)

            reader = PdfReader(input_pdf)
            writer = PdfWriter()
            writer.append(reader)

            # convertir fila completa a diccionario
            datos = {}

            for col in df.columns:
                valor = row[col]
                if pd.notna(valor):
                    
                    # Si es fecha → formatear
                    if isinstance(valor, pd.Timestamp):
                        datos[col] = valor.strftime("%d/%m/%Y")
                    else:
                        datos[col] = str(valor)

            # llenar campos del formulario
            for page in writer.pages:
                writer.update_page_form_field_values(page, datos)

            # ⚠️ SOBRESCRIBE EL ARCHIVO ORIGINAL
            # "wb" borra el contenido anterior y guarda el nuevo
            with open(input_pdf, "wb") as f:
                writer.write(f)

            print(f"PDF sobrescrito: {file}")

print("Proceso terminado ✅")