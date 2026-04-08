import os
from pypdf import PdfReader, PdfWriter

carpeta = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC11-REJILLAS_DIFUSORES\PISO1_2\REFERENCIAS-2\MODIFICADOS"

for archivo in os.listdir(carpeta):
    if archivo.lower().endswith(".pdf"):

        ruta_pdf = os.path.join(carpeta, archivo)

        reader = PdfReader(ruta_pdf)
        writer = PdfWriter()

        writer.clone_document_from_reader(reader)

        total_paginas = len(writer.pages)

        # 🔹 Caso 1: Menor que 5 páginas → eliminar página 3
        if total_paginas < 5:
            if total_paginas >= 3:
                writer.remove_page(2)

        # 🔹 Caso 2: Mayor que 5 y menor que 8 → eliminar página 4 y 5
        elif 5 < total_paginas < 8:
            if total_paginas >= 5:
                writer.remove_page(4)  # primero la 5
                writer.remove_page(3)  # luego la 4

        # Guardar cambios
        with open(ruta_pdf, "wb") as f:
            writer.write(f)

        print(f"Procesado correctamente: {archivo}")