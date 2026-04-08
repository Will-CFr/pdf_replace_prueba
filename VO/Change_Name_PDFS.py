import fitz  # PyMuPDF
import os

# -----------------------------
# CARPETAS
# -----------------------------
carpeta_entrada = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC16-FC-ARRANQUE\P3\H1"
carpeta_salida = os.path.join(carpeta_entrada, "Modificados")

# crear carpeta si no existe
os.makedirs(carpeta_salida, exist_ok=True)

# pagina
change_page = 2  # 0 para la primera página, 1 para la segunda, etc.

# -----------------------------
# TEXTOS
# -----------------------------
texto_viejo = "Código: 31410-PC-TS-011"
texto_nuevo = "Código: 31410-PC-TS-016"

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
        
        # verificar que la página existe
        if change_page < len(doc):
            page = doc[change_page]  # seleccionar página
        else:
            print(f"⚠ La página {change_page} no existe en {archivo}. Se saltará este archivo.")
            doc.close()
            continue
                
        resultados = page.search_for(texto_viejo)

        print("Coincidencias encontradas:", len(resultados))

        if len(resultados) == 0:
            print("⚠ No se encontró el texto")
        else:
            for rect in resultados:

                # tapar texto original
                page.draw_rect(rect, color=None, fill=(1, 1, 1))

                # escribir nuevo texto
                page.insert_text(
                    (rect.x0, rect.y1 - 2),
                    texto_nuevo,
                    fontsize=7.4, # ajuste de tamaño para que encaje mejor
                    fontname="helv",
                    color=(0, 0, 0)
                )

        doc.save(ruta_salida)
        doc.close()

        print("✔ Guardado en Modificados")

print("\nProceso terminado 🚀")