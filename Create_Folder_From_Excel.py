# se va a crear varias carpetas con el nombre de cada celda de un archivo excel, y dentro de cada carpeta se va a crear un archivo con el mismo nombre de la carpeta
import os # import pandas as pd
import re # importamos la libreria os para poder crear carpetas


# -----------------------------------
# RUTA DONDE SE CREARÁN LAS CARPETAS
# -----------------------------------

ruta_file = r"C:\Users\COLD-BIM4\vdiseno\THSSB - COLD IMPORT\PLANOS REV6"

# Crear la carpeta principal si no existe
os.makedirs(ruta_file, exist_ok=True)

# -----------------------------------
# PEGAR NOMBRES DESDE EXCEL
# -----------------------------------

print("\nPegue los nombres copiados desde Excel.")
print("Cuando termine, presione ENTER dos veces:\n")

nombres = []

while True:
    linea = input()

    if linea.strip() == "":
        break

    # Si se copian varias columnas, Excel las separa con tabulaciones
    celdas = linea.split("\t")

    for celda in celdas:
        nombre = celda.strip()

        if nombre:
            nombres.append(nombre)

# -----------------------------------
# CREAR CARPETAS
# -----------------------------------

contador_creadas = 0
contador_existentes = 0

for nombre in nombres:

    # Reemplazar caracteres no permitidos por Windows
    nombre_limpio = re.sub(r'[<>:"/\\|?*]', "-", nombre)
    nombre_limpio = nombre_limpio.rstrip(". ")

    ruta_carpeta = os.path.join(ruta_file, nombre_limpio)

    if not os.path.exists(ruta_carpeta):
        os.makedirs(ruta_carpeta)
        print(f"Carpeta creada: {nombre_limpio}")
        contador_creadas += 1
    else:
        print(f"Ya existe: {nombre_limpio}")
        contador_existentes += 1

# -----------------------------------
# RESUMEN
# -----------------------------------

print("\nProceso finalizado.")
print(f"Carpetas creadas: {contador_creadas}")
print(f"Carpetas que ya existían: {contador_existentes}")

input("\nPresione ENTER para cerrar...")