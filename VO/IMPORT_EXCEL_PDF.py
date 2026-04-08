import os
import pandas as pd
from pypdf import PdfReader, PdfWriter

# ===============================
# RUTAS
# ===============================

excel_path = r"C:\Users\TERMO SISTEMAS\Documents\WilliamCF\BIBLIOTECA - REVIT\Dynamo - OTROS\ejes equipos.xlsx"
sheet_name = "TUB"

pdf_folder = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC04-T_AC&PPR\PH_TAC"

output_folder = os.path.join(pdf_folder, "PDF_LLENADOS")
os.makedirs(output_folder, exist_ok=True)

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

            input_pdf = os.path.join(pdf_folder, file)
            output_pdf = os.path.join(output_folder, file)

            reader = PdfReader(input_pdf)
            writer = PdfWriter()
            writer.append(reader)

            # convertir fila completa a diccionario
            datos = {}

            for col in df.columns:
                valor = row[col]
                if pd.notna(valor):
                    datos[col] = str(valor)
                    # Si es fecha, formatear a dd/mm/yyyy
                    if isinstance(valor, pd.Timestamp):
                        datos[col] = valor.strftime("%d/%m/%Y")
                    else:
                        datos[col] = str(valor)

            # llenar campos
            for page in writer.pages:
                writer.update_page_form_field_values(page, datos)

            # guardar
            with open(output_pdf, "wb") as f:
                writer.write(f)

            print(f"PDF llenado: {file}")

print("Proceso terminado ✅")