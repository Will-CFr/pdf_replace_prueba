from pypdf import PdfReader, PdfWriter
import os
import io
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from pypdf.generic import NameObject, BooleanObject
# -----------------------------------
# RUTA DE LA CARPETA
# -----------------------------------
#carpeta = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC11-REJILLAS_DIFUSORES\PISO6_FC"
carpeta = input("Ingrese la ruta de la carpeta con los PDFs: ")  # Ventana para seleccionar carpetaC:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC11-REJILLAS_DIFUSORES\PISO6_FC
# Es recomendable crearlo en una carpeta que sobreescribilo porque para imágenes a veces no copia la imagen correctamente

output_folder = os.path.join(carpeta, "PDF_MODIFICADOS")
os.makedirs(output_folder, exist_ok=True)

# listar pdf en la carpeta

pdfs = [f for f in os.listdir(carpeta) if f.lower().endswith(".pdf")]



if not pdfs:
    print("No hay PDFs en la carpeta")
    exit()

# -----------------------------------
# PROCESAR CADA PDF
# -----------------------------------
for archivo in pdfs:

    ruta_pdf = os.path.join(carpeta, archivo)
    print("\nProcesando:", archivo)

    reader = PdfReader(ruta_pdf)
    writer = PdfWriter()

    # Verificar que tenga al menos 3 páginas
    if len(reader.pages) < 3:
        print("❌ No tiene página 3")
        continue
    
    # Clonar todo el documento, incluyendo formularios
    writer.clone_document_from_reader(reader)
    # -----------------------------------
    # 1. DETECTAR IMAGEN MÁS GRANDE EN PÁGINA 3
    # -----------------------------------
    pagina3 = writer.pages[2]
    
    #Condicional cuando tengan mas de 6 páginas.
    #pagina4 = reader.pages[3]
    #pagina5 = reader.pages[4]
    
    imagen_pil = None
    area_max = 0

    for img in pagina3.images:
        try:
            img_pil = Image.open(io.BytesIO(img.data))
            ancho, alto = img_pil.size
            area = ancho * alto

            if area > area_max:
                area_max = area
                imagen_pil = img_pil
        except:
            continue

    if imagen_pil is None:
        print("❌ No se encontraron imágenes en página 3")
        continue

    print("✅ Imagen detectada:", imagen_pil.size)

    # -----------------------------------
    # 2. REDUCIR IMAGEN A LA CUARTA PARTE
    # -----------------------------------
    ancho_img, alto_img = imagen_pil.size

    ancho_img = ancho_img / 10
    alto_img = alto_img / 10

    # -----------------------------------
    # 3. OBTENER TAMAÑO DE PÁGINA 2 Y CENTRAR
    # -----------------------------------
    pagina2 = writer.pages[1]

    ancho_pagina = float(pagina2.mediabox.width)
    alto_pagina = float(pagina2.mediabox.height)

    # coordenadas para centrar
    x = (ancho_pagina - ancho_img) / 2
    y = (alto_pagina - alto_img) / 2

    # -----------------------------------
    # 4. CREAR OVERLAY CON REPORTLAB
    # -----------------------------------
    packet = io.BytesIO()
    c = canvas.Canvas(packet, pagesize=(ancho_pagina, alto_pagina))

    temp_img = io.BytesIO()
    imagen_pil.save(temp_img, format="PNG")
    temp_img.seek(0)

    img_reader = ImageReader(temp_img)
    # Aquí se dibuja la imagen en el canvas de ReportLab, centrada según las coordenadas calculadas. El tamaño de la imagen se ajusta a un tercio del tamaño original.
    c.drawImage(img_reader, x, y, width=ancho_img, height=alto_img)
    c.save()

    packet.seek(0)
    overlay_pdf = PdfReader(packet)
    overlay_page = overlay_pdf.pages[0]
    
    # Clona todo el documento, incluyendo formularios
    
    #writer.clone_document_from_reader(reader)
    
    # -----------------------------------
    # 5. INSERTAR IMAGEN EN LAPÁGINA 2    # pagina2.merge_page(overlay_page)
    # -----------------------------------
                            #for page in reader.pages: writer.add_page(page) - error en formularios
                            #Problemas con los formularios, entonces se clona todo el documento antes y luego se hace merge solo en la página 2
    writer.pages[1].merge_transformed_page(     # Aquí se inserta la imagen en la página 2.
        overlay_page, 
        [1, 0, 0, 1, 0, 0])   
    #writer.pages[1].merge_page(overlay_page)  # Clona todo el documento, incluyendo formularios
    # 6. guardar PDF modificado
    # salida cambiando el nombre en la misma carpeta: salida = os.path.join(carpeta, f"MOD_{archivo}")
    #----------------------
    #PROTEGER FORMULARIOS:
    
    if "/AcroForm" in writer._root_object:
        writer._root_object["/AcroForm"].update({
            NameObject("/NeedAppearances"): BooleanObject(True)
        })
    
    salida = os.path.join(output_folder, f"{archivo}") #Guar dar PDF modificado (sobrescribe el original)
    #salida = ruta_pdf #Guar dar PDF modificado (sobrescribe el original)
    
    with open(salida, "wb") as f:
        writer.write(f)

    print("✅ PDF creado:", salida)

print("\nProceso terminado.")