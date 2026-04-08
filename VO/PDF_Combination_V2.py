import os
from pypdf import PdfReader, PdfWriter

# -----------------------------------
# RUTAS
# -----------------------------------
pdf_base_path = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC11-REJILLAS_DIFUSORES\31410-PC-TS-011 PROTOCOLO DE INSPECCIÓN DE REJILLAS Y DIFUSORES REV0 3 pg.pdf"

carpeta = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC11-REJILLAS_DIFUSORES\PISO1_2\REFERENCIAS-2"

output_folder = os.path.join(carpeta, "MODIFICADOS")
os.makedirs(output_folder, exist_ok=True)

# -----------------------------------
# PROCESO
# -----------------------------------
for archivo in os.listdir(carpeta):
    if archivo.lower().endswith(".pdf"):

        writer = PdfWriter()

        # 1️⃣ Append clona correctamente el base
        writer.append(pdf_base_path)

        # 2️⃣ Append el PDF FC (ya sin campos)
        ruta_pdf = os.path.join(carpeta, archivo)
        writer.append(ruta_pdf)

        salida = os.path.join(output_folder, archivo)

        with open(salida, "wb") as f:
            writer.write(f)

        print(f"Procesado: {archivo}")

print("Proceso terminado.")