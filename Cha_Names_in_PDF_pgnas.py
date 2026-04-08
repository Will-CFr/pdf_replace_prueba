import fitz  # PyMuPDF
import os

# -----------------------------
# CARPETAS
# -----------------------------
carpeta_entrada = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC15-VF-ARRANQUE\P0_P8\P1ALP5\COMBINADOS"  # Carpeta con los PDFs a modificar
carpeta_salida = os.path.join(carpeta_entrada, "Modificados")

# crear carpeta si no existe
os.makedirs(carpeta_salida, exist_ok=True)

# -----------------------------
# TEXTOS (REEMPLAZOS)
# -----------------------------
reemplazos = [
    ("Código: 31410-PC-TS-011", "Código: 31410-PC-TS-0015"),
    ("Fecha: 25/08/2025", "Fecha: 10/02/2026")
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

        # -----------------------------
        # RECORRER TODAS LAS PÁGINAS
        # -----------------------------
        for page_num in range(len(doc)):
            page = doc[page_num]

            print(f"  → Página {page_num + 1}")

            # -----------------------------
            # REEMPLAZOS
            # -----------------------------
            for texto_viejo, texto_nuevo in reemplazos:

                resultados = page.search_for(texto_viejo)

                print(f"    Buscando: {texto_viejo}")
                print(f"    Coincidencias: {len(resultados)}")

                for rect in resultados:

                    # tapar texto original
                    page.draw_rect(rect, color=None, fill=(1, 1, 1))

                    # escribir nuevo texto
                    page.insert_text(
                        (rect.x0, rect.y1 - 2),
                        texto_nuevo,
                        fontsize=7,
                        fontname="helv",
                        color=(0, 0, 0)
                    )

        # guardar PDF modificado
        doc.save(ruta_salida)
        doc.close()

        print("✔ Guardado en Modificados")

print("\nProceso terminado 🚀")