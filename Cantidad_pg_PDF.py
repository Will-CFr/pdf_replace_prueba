import os
from pypdf import PdfReader

# -----------------------------------
# RUTA DE LA CARPETA
# -----------------------------------
#carpeta = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC11-REJILLAS_DIFUSORES\PISO5_FC"
carpeta = input("Ingrese la ruta de la carpeta con los PDFs: ")  # Ventana para seleccionar carpeta
# -----------------------------------
# RECORRER LOS PDF
# -----------------------------------
total_paginas = 0

for archivo in os.listdir(carpeta):
    if archivo.lower().endswith(".pdf"):
        ruta_pdf = os.path.join(carpeta, archivo)
        
        reader = PdfReader(ruta_pdf)
        num_paginas = len(reader.pages)
        
        print(f"{archivo} → {num_paginas} páginas")
        
        total_paginas += num_paginas

print("\n==============================")
print(f"TOTAL DE PÁGINAS: {total_paginas}")