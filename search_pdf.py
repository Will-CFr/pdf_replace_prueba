import os

# -----------------------------
# CARPETAS
# -----------------------------
carpeta_entrada_defecto = r"F:\06_RESPALDOS\HP DISCO D\05 UNI"  # Carpeta con los PDFs a modificar
# Si se presiona solo Enter, se usa la carpeta por defecto

carpeta_entrada = input(f"Ingrese la carpeta de entrada (Enter para usar: {carpeta_entrada_defecto}): ").strip().strip('"')
if not carpeta_entrada:
    carpeta_entrada = carpeta_entrada_defecto

if not os.path.isdir(carpeta_entrada):
    raise SystemExit(f"La carpeta no existe: {carpeta_entrada}")
#ingresar extensión de los archivos a modificar

ingresar_extension = input("Ingrese la extensión de los archivos a modificar (por ejemplo, .pdf): ")

carpeta_salida = os.path.join(carpeta_entrada, "Modificados")

# crear carpeta si no existe
os.makedirs(carpeta_salida, exist_ok=True)

# -----------------------------
# OBTENER TODOS LOS ARCHIVOS (incluye subcarpetas)
# -----------------------------
ingresar_extension = ingresar_extension.strip().lower()
if not ingresar_extension.startswith("."):
    ingresar_extension = "." + ingresar_extension

lista_pdfs = []
for raiz, carpetas, archivos in os.walk(carpeta_entrada):
    # evitar volver a procesar la carpeta de salida
    carpetas[:] = [c for c in carpetas if os.path.join(raiz, c) != carpeta_salida]
    for archivo in archivos:
        if archivo.lower().endswith(ingresar_extension):
            lista_pdfs.append(os.path.join(raiz, archivo))

print(f"Se encontraron {len(lista_pdfs)} archivos {ingresar_extension}")
for ruta in lista_pdfs:
    print(ruta)

# -----------------------------
# EXPORTAR LISTADO A CSV (se abre directo en Excel)
# -----------------------------
import csv

ruta_csv = os.path.join(carpeta_salida, "listado_archivos.csv")
with open(ruta_csv, "w", newline="", encoding="utf-8-sig") as f:
    escritor = csv.writer(f, delimiter=";")
    escritor.writerow(["Nombre", "Subcarpeta", "Ruta completa"])
    for ruta in lista_pdfs:
        subcarpeta = os.path.relpath(os.path.dirname(ruta), carpeta_entrada)
        escritor.writerow([os.path.basename(ruta), "" if subcarpeta == "." else subcarpeta, ruta])

print(f"Listado exportado en: {ruta_csv}")