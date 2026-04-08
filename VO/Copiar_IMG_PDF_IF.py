from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, BooleanObject
import os
import io
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader

# -----------------------------------
# RUTA
# -----------------------------------
carpeta = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC11-REJILLAS_DIFUSORES\PISO1_2\REFERENCIAS-2\MODIFICADOS"

pdfs = [f for f in os.listdir(carpeta) if f.lower().endswith(".pdf")]

if not pdfs:
    print("No hay PDFs en la carpeta")
    exit()

# -----------------------------------
# FUNCIÓN: OBTENER IMAGEN MÁS GRANDE
# -----------------------------------
def obtener_imagen_mayor(pagina):
    imagen_pil = None
    area_max = 0

    for img in pagina.images:
        try:
            img_pil = Image.open(io.BytesIO(img.data))
            ancho, alto = img_pil.size
            area = ancho * alto

            if area > area_max:
                area_max = area
                imagen_pil = img_pil
        except:
            continue

    return imagen_pil


# -----------------------------------
# PROCESAR PDFs
# -----------------------------------
for archivo in pdfs:

    ruta_pdf = os.path.join(carpeta, archivo)
    print("\nProcesando:", archivo)

    reader = PdfReader(ruta_pdf)
    writer = PdfWriter()

    total_paginas = len(reader.pages)

    if total_paginas < 3:
        print("❌ No tiene suficientes páginas")
        continue

    writer.clone_document_from_reader(reader)

    # -----------------------------------
    # CONDICIÓN
    # -----------------------------------
    if total_paginas < 5:
        print("➡ Menor a 5 páginas: página 3 → 2")
        origen_destino = [(2, 1)]
    else:
        print("➡ 5 o más páginas:")
        print("   página 4 → 2")
        print("   página 5 → 3")
        origen_destino = [(3, 1), (4, 2)]

    # -----------------------------------
    # PROCESAR CADA COPIA
    # -----------------------------------
    for origen, destino in origen_destino:

        if origen >= total_paginas or destino >= total_paginas:
            continue

        pagina_origen = writer.pages[origen]
        pagina_destino = writer.pages[destino]

        imagen_pil = obtener_imagen_mayor(pagina_origen)

        if imagen_pil is None:
            print(f"❌ No se encontró imagen en página {origen+1}")
            continue

        print(f"✅ Imagen detectada en página {origen+1}: {imagen_pil.size}")

        # Reducir imagen
        ancho_img, alto_img = imagen_pil.size
        ancho_img /= 3
        alto_img /= 3

        # Tamaño página destino
        ancho_pagina = float(pagina_destino.mediabox.width)
        alto_pagina = float(pagina_destino.mediabox.height)

        x = (ancho_pagina - ancho_img) / 2
        y = (alto_pagina - alto_img) / 2

        # Crear overlay
        packet = io.BytesIO()
        c = canvas.Canvas(packet, pagesize=(ancho_pagina, alto_pagina))

        temp_img = io.BytesIO()
        imagen_pil.save(temp_img, format="PNG")
        temp_img.seek(0)

        img_reader = ImageReader(temp_img)
        c.drawImage(img_reader, x, y, width=ancho_img, height=alto_img)
        c.save()

        packet.seek(0)
        overlay_pdf = PdfReader(packet)
        overlay_page = overlay_pdf.pages[0]

        # 🔥 CAMBIO IMPORTANTE (NO BORRA CAMPOS)
        pagina_destino.merge_transformed_page(
            overlay_page,
            [1, 0, 0, 1, 0, 0]
        )

    # -----------------------------------
    # PROTEGER FORMULARIOS
    # -----------------------------------
    if "/AcroForm" in writer._root_object:
        writer._root_object["/AcroForm"].update(
            {NameObject("/NeedAppearances"): BooleanObject(True)}
        )

    # -----------------------------------
    # GUARDAR (SOBRESCRIBE ORIGINAL)
    # -----------------------------------
    with open(ruta_pdf, "wb") as f:
        writer.write(f)

    print("✅ PDF sobrescrito:", archivo)

print("\nProceso terminado.")