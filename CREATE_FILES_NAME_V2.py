import os
import shutil

# -----------------------------------
# RUTA DEL PDF BASE (ORIGEN)
# -----------------------------------
ruta_pdf = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC15-VF-ARRANQUE\31410-PC-TS-015 FORMATO DE PRUEBA DE ARRANQUE DE VENTILACIÓN MECÁNICA.pdf"

# -----------------------------------
# CARPETA DESTINO
# -----------------------------------
#carpeta_pdfs = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC03_UNI_INT_VRV\P0"
carpeta_pdfs = input("Ingrese la ruta de la carpeta destino para las copias: ")  # Ventana para seleccionar carpeta
# Crear carpeta si no existe
os.makedirs(carpeta_pdfs, exist_ok=True)

# -----------------------------------
# OBTENER NOMBRE BASE
# -----------------------------------

nombre_base = os.path.basename(ruta_pdf)
nombre_sin_ext, extension = os.path.splitext(nombre_base)

# -----------------------------------
# PEGAR LISTA DESDE EXCEL
# -----------------------------------

print("\nPega los códigos (uno por línea) y presiona ENTER dos veces:\n")

codigos = []
while True:
    linea = input()
    if linea == "":
        break
    codigos.append(linea.strip())

# -----------------------------------
# CREAR COPIAS EN CARPETA DESTINO
# -----------------------------------
for codigo in codigos:
    nuevo_nombre = f"{nombre_sin_ext}-{codigo}{extension}"
    ruta_destino = os.path.join(carpeta_pdfs, nuevo_nombre)

    if not os.path.exists(ruta_destino):
        shutil.copy(ruta_pdf, ruta_destino)
        print(f"Creado: {nuevo_nombre}")
    else:
        print(f"Ya existe: {nuevo_nombre}")