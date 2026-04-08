import os
import pandas as pd
from pypdf import PdfWriter, PdfReader

# ==========================================
# RUTAS
# ==========================================

excel_path = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC06-DUCTOS\DUCTOS_DATOS.xlsx"
sheet_name = "P1_2VF"

carpeta_base = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PLANOS_APROBADOS\PISO2-PUBLICADO"   # PDFs SKT
carpeta_pdfs = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC06-DUCTOS\PISO2-VENT\PDF_MODIFICADOS"   # PDFs FC

# carpeta salida
output_folder = os.path.join(carpeta_pdfs, "COMBINADOS")
os.makedirs(output_folder, exist_ok=True)

# ==========================================
# LEER EXCEL
# ==========================================

df = pd.read_excel(excel_path, sheet_name=sheet_name)

# limpiar nombres columnas
df.columns = df.columns.str.strip().str.upper()

# ==========================================
# DETECTAR COLUMNAS SKT AUTOMÁTICAMENTE
# ==========================================

columnas_skt = [col for col in df.columns if col.startswith("SKT")]

if "EQUIPO" not in df.columns or not columnas_skt:
    raise ValueError(
        f"El Excel debe tener columna 'EQUIPO' y al menos una columna SKT. Detectadas: {list(df.columns)}"
    )

print("Columnas SKT detectadas:", columnas_skt)

# ==========================================
# LIMPIAR VALORES (ROBUSTO)
# ==========================================

df["EQUIPO"] = df["EQUIPO"].apply(
    lambda x: str(x).strip().upper() if pd.notna(x) else ""
)

for col in columnas_skt:
    df[col] = df[col].apply(
        lambda x: str(x).strip().upper() if pd.notna(x) else ""
    )

# ==========================================
# CREAR RELACIÓN EQUIPO → LISTA DE SKT
# ==========================================

mapa_equipo_skt = {}

for _, row in df.iterrows():
    equipo = row["EQUIPO"]

    lista_skts = [
        row[col]
        for col in columnas_skt
        if row[col] != "" and row[col] != "NAN"
    ]

    # elimina duplicados manteniendo orden
    lista_skts = list(dict.fromkeys(lista_skts))

    mapa_equipo_skt[equipo] = lista_skts

print("Relaciones cargadas:", len(mapa_equipo_skt))

# ==========================================
# INDEXAR PDFs BASE (SKT)
# ==========================================

mapa_base = {}

for archivo in os.listdir(carpeta_base):
    if archivo.lower().endswith(".pdf"):

        nombre = os.path.splitext(archivo)[0].upper()

        mapa_base[nombre] = os.path.join(carpeta_base, archivo)

print("Planos SKT encontrados:", len(mapa_base))

# ==========================================
# PROCESAR PDFs FC
# ==========================================

procesados = 0
errores = 0

for archivo_fc in os.listdir(carpeta_pdfs):

    if not archivo_fc.lower().endswith(".pdf"):
        continue

    ruta_fc = os.path.join(carpeta_pdfs, archivo_fc)
    nombre_fc = archivo_fc.upper()

    # --------------------------------------
    # buscar equipo dentro del nombre FC
    # --------------------------------------

    equipo_encontrado = None

    for equipo in mapa_equipo_skt:
        if equipo in nombre_fc:
            equipo_encontrado = equipo
            break

    if not equipo_encontrado:
        print(f"No se encontró equipo en: {archivo_fc}")
        errores += 1
        continue

    # --------------------------------------
    # buscar PDFs SKT correspondientes
    # --------------------------------------

    lista_skts = mapa_equipo_skt[equipo_encontrado]
    rutas_base = []

    for skt in lista_skts:

        encontrado = False

        # búsqueda flexible dentro del nombre del PDF base
        for clave_pdf, ruta_pdf in mapa_base.items():
            if skt in clave_pdf:
                rutas_base.append(ruta_pdf)
                encontrado = True
                break

        if not encontrado:
            print(f"No se encontró PDF para SKT {skt}")

    if not rutas_base:
        print(f"No hay planos SKT válidos para {archivo_fc}")
        errores += 1
        continue

    try:
        # ======================================
        # COMBINAR PDFs
        # ======================================

        writer = PdfWriter()

        reader_fc = PdfReader(ruta_fc)

        # clona FC completo (formularios intactos)
        writer.clone_document_from_reader(reader_fc)

        # agrega todos los SKT encontrados
        for ruta_base in rutas_base:
            reader_base = PdfReader(ruta_base)
            for page in reader_base.pages:
                writer.add_page(page)

        # ======================================
        # GUARDAR
        # ======================================

        salida_path = os.path.join(output_folder, archivo_fc)

        with open(salida_path, "wb") as f:
            writer.write(f)

        print(f"OK → {archivo_fc}")
        procesados += 1

    except Exception as e:
        print(f"Error procesando {archivo_fc}: {e}")
        errores += 1

# ==========================================
# RESUMEN FINAL
# ==========================================

print("\n======================")
print("Proceso terminado")
print("Procesados:", procesados)
print("Errores:", errores)
print("Salida en:", output_folder)