import csv
import os
import shutil

# -----------------------------
# CONFIGURACIÓN
# -----------------------------
carpeta_entrada_defecto = r"F:\06_RESPALDOS\HP DISCO D\05 UNI"  # Carpeta con todos los PDFs
MOVER = True  # True = mover los archivos; False = solo copiarlos

# -----------------------------
# CARPETAS
# -----------------------------
carpeta_entrada = input(f"Ingrese la carpeta de entrada (Enter para usar: {carpeta_entrada_defecto}): ").strip().strip('"')
if not carpeta_entrada:
    carpeta_entrada = carpeta_entrada_defecto

if not os.path.isdir(carpeta_entrada):
    raise SystemExit(f"La carpeta no existe: {carpeta_entrada}")

# carpeta de traslado (se crea si no existe)
carpeta_traslado = input("Ingrese la carpeta de traslado (destino): ").strip().strip('"')
if not carpeta_traslado:
    raise SystemExit("Debe indicar la carpeta de traslado.")
os.makedirs(carpeta_traslado, exist_ok=True)

extension = input("Ingrese la extensión de los archivos (Enter para .pdf): ").strip() or ".pdf"
if not extension.startswith("."):
    extension = "." + extension
extension = extension.lower()

ruta_csv = input("Ingrese la ruta del CSV con los archivos a trasladar: ").strip().strip('"')
if not os.path.isfile(ruta_csv):
    raise SystemExit(f"El CSV no existe: {ruta_csv}")


# -----------------------------
# LEER CSV (nombres en la primera columna)
# -----------------------------
def leer_nombres_csv(ruta):
    # utf-8-sig quita el BOM; si falla, se intenta latin-1 (típico de Excel en Windows)
    for codificacion in ("utf-8-sig", "latin-1"):
        try:
            with open(ruta, newline="", encoding=codificacion) as f:
                muestra = f.read(4096)
                f.seek(0)
                try:
                    dialecto = csv.Sniffer().sniff(muestra, delimiters=",;\t")
                except csv.Error:
                    dialecto = csv.excel
                return [fila[0].strip() for fila in csv.reader(f, dialecto) if fila and fila[0].strip()]
        except UnicodeDecodeError:
            continue
    raise SystemExit("No se pudo leer el CSV por su codificación.")


def normalizar(nombre):
    """Nombre en minúsculas y sin la extensión, para comparar."""
    base = os.path.basename(nombre.strip())
    sin_ext, ext = os.path.splitext(base)
    return (sin_ext if ext.lower() == extension else base).lower()


buscados = {normalizar(n): n for n in leer_nombres_csv(ruta_csv)}

# -----------------------------
# TRASLADAR
# -----------------------------
archivos = {
    normalizar(f): f
    for f in os.listdir(carpeta_entrada)
    if f.lower().endswith(extension) and os.path.isfile(os.path.join(carpeta_entrada, f))
}

trasladados = 0
no_encontrados = []

for clave, original in buscados.items():
    archivo = archivos.get(clave)
    if archivo is None:
        no_encontrados.append(original)
        continue
    origen = os.path.join(carpeta_entrada, archivo)
    destino = os.path.join(carpeta_traslado, archivo)
    if MOVER:
        shutil.move(origen, destino)
    else:
        shutil.copy2(origen, destino)
    trasladados += 1
    print(f"OK: {archivo}")

print(f"\n{'Movidos' if MOVER else 'Copiados'}: {trasladados} de {len(buscados)}")
if no_encontrados:
    print(f"No encontrados ({len(no_encontrados)}):")
    for n in no_encontrados:
        print(f"  - {n}")
