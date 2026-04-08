from pypdf import PdfReader
import os

# Ruta de tu carpeta
carpeta = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC11-REJILLAS_DIFUSORES\PISO4_FC\PISO4_FC_MOD"

# Buscar todos los PDFs
pdfs = [f for f in os.listdir(carpeta) if f.lower().endswith(".pdf")]

if not pdfs:
    print("No hay PDFs en la carpeta.")
    exit()

print(f"Se encontraron {len(pdfs)} PDFs\n")

for archivo in pdfs:
    ruta_pdf = os.path.join(carpeta, archivo)

    print("=" * 50)
    print("Archivo:", archivo)

    try:
        reader = PdfReader(ruta_pdf)

        # Verificar que tenga al menos 3 páginas
        if len(reader.pages) < 3:
            print("❌ No tiene página 3")
            continue

        pagina = reader.pages[2]  # página 3

        # Verificar recursos
        if "/Resources" not in pagina:
            print("No hay recursos en la página")
            continue

        if "/XObject" not in pagina["/Resources"]:
            print("No hay XObject en la página 3")
            continue

        xObject = pagina["/Resources"]["/XObject"].get_object()

        hay_imagenes = False

        for nombre in xObject:
            objeto = xObject[nombre]

            if objeto.get("/Subtype") == "/Image":
                hay_imagenes = True
                print("✅ Imagen encontrada:", nombre)
                print("   Tamaño:", objeto.get("/Width"), "x", objeto.get("/Height"))

        if not hay_imagenes:
            print("No hay imágenes en página 3")

    except Exception as e:
        print("Error leyendo PDF:", e)