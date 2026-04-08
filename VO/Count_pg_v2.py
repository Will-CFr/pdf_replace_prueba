import os
from pypdf import PdfReader
import tkinter as tk
from tkinter import filedialog

# -----------------------------------
# VENTANA PARA SELECCIONAR CARPETA
# -----------------------------------
root = tk.Tk()
root.withdraw()  # Oculta ventana principal

carpeta = filedialog.askdirectory(title="Selecciona la carpeta con PDFs")

if not carpeta:
    print("No se seleccionó ninguna carpeta.")
    exit()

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