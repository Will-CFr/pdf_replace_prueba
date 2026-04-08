import fitz  # PyMuPDF
import os

# -----------------------------
# CARPETA BASE
# -----------------------------

#carpeta_pdfs = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC11-REJILLAS_DIFUSORES\P0\prueba"
carpeta_pdfs = input("Introduce la ruta de la carpeta con los PDFs a limpiar de anotaciones: ")

output_folder = os.path.join(carpeta_pdfs, "LIMPIOS")
os.makedirs(output_folder, exist_ok=True)

# -----------------------------
# TIPOS A ELIMINAR (por nombre)
# -----------------------------
tipos_eliminar = {
    "Highlight",
    "Underline",
    "StrikeOut",
    "Squiggly",
    "Text", #comentarios
    "Square",
    "Circle",
    "Ink",
    "FreeText",
    #"Polygon", #anotaciones de dibujo a mano alzada nubes
    "PolyLine", #anotaciones de dibujo a mano alzada líneas nubes
}

# -----------------------------
# PROCESO
# -----------------------------
for archivo in os.listdir(carpeta_pdfs):

    if archivo.lower().endswith(".pdf"):
        ruta_pdf = os.path.join(carpeta_pdfs, archivo)

        print(f"Procesando: {archivo}")

        doc = fitz.open(ruta_pdf)

        for page in doc:
            annot = page.first_annot

            while annot:
                siguiente = annot.next  # guardar antes de borrar

                tipo = annot.type[1]  # 👈 nombre del tipo

                # Eliminar solo anotaciones (NO formularios)
                if tipo in tipos_eliminar:
                    page.delete_annot(annot)

                annot = siguiente

        ruta_salida = os.path.join(output_folder, archivo)
        doc.save(ruta_salida)
        doc.close()

print("✅ PDFs limpiados correctamente")