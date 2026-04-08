import os
from pypdf import PdfReader, PdfWriter

# Ruta de la carpeta
carpeta = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC11-REJILLAS_DIFUSORES\PISO3_FC\PDF_LLENADOS"

for archivo in os.listdir(carpeta):
    if archivo.lower().endswith(".pdf"):
        ruta_pdf = os.path.join(carpeta, archivo)
        
        reader = PdfReader(ruta_pdf)
        writer = PdfWriter()

        # Verificamos que tenga al menos 3 páginas
        if len(reader.pages) >= 3:
            for i in range(len(reader.pages)):
                if i != 2:  # Índice 2 = página 3
                    writer.add_page(reader.pages[i])

            # Guardamos sobre el mismo archivo
            with open(ruta_pdf, "wb") as f:
                writer.write(f)

            print(f"Página 3 eliminada en: {archivo}")
        else:
            print(f"{archivo} no tiene 3 páginas, se omitió.")