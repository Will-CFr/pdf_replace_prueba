import os
import fitz  # PyMuPDF

# -----------------------------
# CARPETA CON LOS PDF
# -----------------------------
carpeta = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC11-REJILLAS_DIFUSORES\PISO8\PDF_MODIFICADOS\PDF_MODIFICADOS"

# -----------------------------
# PDF QUE SE VA A COLOCAR ENCIMA
# -----------------------------
overlay_pdf = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PLANOS_APROBADOS\PISO8-PUBLICADO\Nueva carpeta\31410-TS-SK-ME-AA-P8-00131_0-PLANTA PISO 08_SECTOR 02.pdf"

overlay_doc = fitz.open(overlay_pdf)

# -----------------------------
# RECORRER PDFs
# -----------------------------
for archivo in os.listdir(carpeta):

    if archivo.lower().endswith(".pdf") and not archivo.startswith("MOD_"):

        ruta_pdf = os.path.join(carpeta, archivo)

        doc = fitz.open(ruta_pdf)

        if len(doc) >= 3:

            pagina = doc.load_page(2)  # página 3

            rect = pagina.rect

            pagina.show_pdf_page(rect, overlay_doc, 0)

        salida = os.path.join(carpeta, "MOD_" + archivo)

        doc.save(salida, garbage=4, deflate=True)

        doc.close()

        print("Procesado:", archivo)

print("Terminado")