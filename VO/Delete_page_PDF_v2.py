import os
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject

carpeta = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC11-REJILLAS_DIFUSORES\PISO4_FC\PDF_LLENADOS"

for archivo in os.listdir(carpeta):
    if archivo.lower().endswith(".pdf"):
        ruta_pdf = os.path.join(carpeta, archivo)

        reader = PdfReader(ruta_pdf)
        writer = PdfWriter()

        if len(reader.pages) >= 3:
            for i in range(len(reader.pages)):
                if i != 2:
                    writer.add_page(reader.pages[i]) # Se empezo a copiar páginas una x una para evitar problemas con formularios
                    # Se tiene problemas porque los formularios están asociados a la página 3, 
                    # entonces al eliminarla se pierde la referencia y el PDF queda corrupto. Al copiar página por página, se mantiene la referencia aunque la página 3 ya no exista.
                    # writer.clone_document_from_reader(reader) # Clonar el documento para mantener los formularios
                    # writer.remove_page(2)  # índice 2 = página 3
            # 👇 Copiar el formulario si existe
            if "/AcroForm" in reader.trailer["/Root"]:
                writer._root_object.update({
                    NameObject("/AcroForm"): reader.trailer["/Root"]["/AcroForm"]
                })

            with open(ruta_pdf, "wb") as f:
                writer.write(f)

            print(f"Procesado: {archivo}")