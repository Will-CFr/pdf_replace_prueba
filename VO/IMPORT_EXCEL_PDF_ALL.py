import os
import pandas as pd
from pypdf import PdfReader, PdfWriter

# ===============================
# RUTAS
# ===============================

excel_path = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\ARCHIVOS PARA TUBERÍAS DE COBRE\PG-EQP-07-F1 Plan. Eqp. Calib_TS.xlsx"
sheet_name = "P_PRE"

pdf_folder = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC09_P_PRE"

# ===============================
# LEER EXCEL
# ===============================

df = pd.read_excel(excel_path, sheet_name=sheet_name)

# ===============================
# RECORRER FILAS DEL EXCEL
# ===============================

for index, row in df.iterrows():

    print(f"Procesando fila {index+1}...")

    # convertir fila a diccionario
    datos = {}

    for col in df.columns:
        valor = row[col]

        if pd.notna(valor):

            # formatear fechas
            if isinstance(valor, pd.Timestamp):
                datos[col] = valor.strftime("%d/%m/%Y")
            else:
                datos[col] = str(valor)

    # ===============================
    # RECORRER TODOS LOS PDF
    # ===============================

    for file in os.listdir(pdf_folder):

        if file.lower().endswith(".pdf"):

            input_pdf = os.path.join(pdf_folder, file)

            reader = PdfReader(input_pdf)
            writer = PdfWriter()
            writer.append(reader)

            # llenar formulario
            for page in writer.pages:
                writer.update_page_form_field_values(page, datos)

            # sobrescribir PDF
            with open(input_pdf, "wb") as f:
                writer.write(f)

            print(f"PDF sobrescrito: {file}")

print("Proceso terminado ✅")