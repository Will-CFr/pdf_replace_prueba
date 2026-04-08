import fitz  # PyMuPDF
import os

# -----------------------------
# CARPETAS
# -----------------------------
carpeta_entrada = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC16-FC-ARRANQUE\P3\PLANO_ACTUALIZADO_R1\RELLANDO_3PG"  # Carpeta con los PDFs a modificar
carpeta_salida = os.path.join(carpeta_entrada, "Modificados")

# crear carpeta si no existe
os.makedirs(carpeta_salida, exist_ok=True)

# -----------------------------
# PAGINA
# -----------------------------
change_page = int(input("Ingrese el número de página a modificar (ejemplo: 1): "))-1  # Restar 1 para índice basado en 0 para pypdf o pymupdf

# -----------------------------
# TEXTOS (REEMPLAZOS)
# -----------------------------
reemplazos = [
    ("Código: 31410-PC-TS-011", "Código: 31410-PC-TS-0016"),
    ("Fecha: 25/08/2025", "Fecha: 09/02/2026")
    
]

# -----------------------------
# RECORRER PDFs
# -----------------------------
for archivo in os.listdir(carpeta_entrada):

    if archivo.lower().endswith(".pdf"):

        ruta_pdf = os.path.join(carpeta_entrada, archivo)
        ruta_salida = os.path.join(carpeta_salida, archivo)

        print(f"\nProcesando: {archivo}")

        # abrir PDF
        doc = fitz.open(ruta_pdf)

        # validar página
        if change_page < len(doc):
            page = doc[change_page]
        else:
            print(f"⚠ La página {change_page + 1} no existe en {archivo}")
            doc.close()
            continue

        # -----------------------------
        # REEMPLAZOS
        # -----------------------------
        for texto_viejo, texto_nuevo in reemplazos:

            resultados = page.search_for(texto_viejo)

            print(f"Buscando: {texto_viejo}")
            print("Coincidencias encontradas:", len(resultados))

            if len(resultados) == 0:
                print("⚠ No se encontró el texto")
            else:
                for rect in resultados:

                    # tapar texto originala
                    page.draw_rect(rect, color=None, fill=(1, 1, 1))

                    # escribir nuevo texto
                    page.insert_text(
                        (rect.x0, rect.y1 - 2),  # ajuste fino vertical
                        texto_nuevo,
                        fontsize=7,  # puedes ajustar si quieres
                        fontname="helv",
                        color=(0, 0, 0)
                    )

        # guardar PDF modificado
        doc.save(ruta_salida)
        doc.close()

        print("✔ Guardado en Modificados")

print("\nProceso terminado 🚀")