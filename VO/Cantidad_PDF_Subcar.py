import os
from pypdf import PdfReader

# -----------------------------------
# RUTA DE LA CARPETA PRINCIPAL
# -----------------------------------
carpeta = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC06-DUCTOS"

# -----------------------------------
# RECORRER TODOS LOS PDF (INCLUYE SUBCARPETAS)
# -----------------------------------
total_paginas = 0

print("==============================================")
print("        REPORTE DE PDF POR CARPETAS")
print("==============================================\n")

for raiz, subcarpetas, archivos in os.walk(carpeta):

    # Mostrar encabezado de cada carpeta
    print(f"\n📂 CARPETA: {raiz}")
    print("----------------------------------------------")

    for archivo in archivos:
        if archivo.lower().endswith(".pdf"):
            
            ruta_pdf = os.path.join(raiz, archivo)

            try:
                reader = PdfReader(ruta_pdf)
                num_paginas = len(reader.pages)

                print(f"{archivo} → {num_paginas} páginas")

                total_paginas += num_paginas

            except Exception as e:
                print(f"{archivo} → ERROR: {e}")

print("\n==============================================")
print(f"TOTAL GENERAL DE PÁGINAS: {total_paginas}")
print("==============================================")