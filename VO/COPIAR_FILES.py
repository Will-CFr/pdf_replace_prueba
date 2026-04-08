import os
import shutil
import glob

# -----------------------------------
# RUTA
# -----------------------------------
ruta = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC06-DUCTOS\PISO4-FANCOILS"

# -----------------------------------
# CODIGO BASE
# -----------------------------------
codigo_base = input("Ingresa el código base: ")

# -----------------------------------
# BUSCAR ARCHIVO BASE
# -----------------------------------
archivos = glob.glob(os.path.join(ruta, f"*{codigo_base}.pdf"))

if not archivos:
    print("No se encontró el archivo base")
    exit()

archivo_base = archivos[0]
nombre_base = os.path.basename(archivo_base)

# -----------------------------------
# PEGAR LISTA DESDE EXCEL
# -----------------------------------
print("\nPega los códigos (uno por línea) y presiona ENTER dos veces:\n")

lineas = []
while True:
    linea = input()
    if linea == "":
        break
    lineas.append(linea.strip())

codigos = lineas

# -----------------------------------
# CREAR COPIAS
# -----------------------------------
for codigo in codigos:

    nuevo_nombre = nombre_base.replace(codigo_base, codigo)
    ruta_destino = os.path.join(ruta, nuevo_nombre)

    shutil.copy(archivo_base, ruta_destino)

    print(f"Creado: {nuevo_nombre}")