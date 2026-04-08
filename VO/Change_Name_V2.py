import fitz

pdf_entrada = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC16-FC-ARRANQUE\P3\H1\331410-PC-TS-016 FORMATO DE PRUEBA DE ARRANQUE DE FAN COILS-FC-03-03.pdf"
pdf_salida = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC16-FC-ARRANQUE\P3\H1\331410-PC-TS-016 FORMATO DE PRUEBA DE ARRANQUE DE FAN COILS-FC-03-03_Edit.pdf"

texto_viejo = "Código: 31410-PC-TS-010"
texto_nuevo = "Código: 31410-PC-TS-016"

doc = fitz.open(pdf_entrada)
page = doc[0] # Solo editamos la primera página

resultados = page.search_for(texto_viejo)

print("Coincidencias encontradas:", len(resultados))

for rect in resultados:

    # 1. Tapar el texto original (sin borde)
    page.draw_rect(rect, color=None, fill=(1, 1, 1))

    # 2. Escribir el nuevo texto
    page.insert_text(
        (rect.x0, rect.y1 - 2),  # ajuste vertical fino
        texto_nuevo,
        fontsize=8.5,
        fontname="helv",
        color=(0, 0, 0)
    )

doc.save(pdf_salida)
doc.close()

print("Texto reemplazado correctamente")