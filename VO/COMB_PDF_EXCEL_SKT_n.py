import os
import pandas as pd
from pypdf import PdfWriter, PdfReader

# ==========================================
# RUTAS
# ==========================================

excel_path = r"C:\Users\TERMO SISTEMAS\Documents\WilliamCF\CALIDAD - BIBLIOTECA ULIMA\DATOS VENTILADORES BIBLIOTECA.xlsx"
sheet_name = "P8"

carpeta_base = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PLANOS_APROBADOS\PISO8-PUBLICADO"
carpeta_pdfs = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC01-EQUIPOS DE VENTILACIÓN\PISO8"

output_folder = os.path.join(carpeta_pdfs, "COMBINADOS")
os.makedirs(output_folder, exist_ok=True)

# ==========================================
# LEER EXCEL
# ==========================================

df = pd.read_excel(excel_path, sheet_name=sheet_name)
df.columns = df.columns.str.strip().str.upper()

# detectar columnas SKT automáticamente
columnas_skt = [col for col in df.columns if col.startswith("SKT")]

if "EQUIPO" not in df.columns or not columnas_skt:
    raise ValueError(
        f"El Excel debe tener columna 'EQUIPO' y al menos una SKT. Detectadas: {list(df.columns)}"
    )

print("Columnas SKT detectadas:", columnas_skt)

# ==========================================
# LIMPIAR VALORES
# ==========================================

df["EQUIPO"] = df["EQUIPO"].apply(
    lambda x: str(x).strip().upper() if pd.notna(x) else ""
)

for col in columnas_skt:
    df[col] = df[col].apply(
        lambda x: str(x).strip().upper() if pd.notna(x) else ""
    )

# ==========================================
# CREAR RELACIÓN EQUIPO → SKT
# ==========================================

mapa_equipo_skt = {}

for _, row in df.iterrows():
    equipo = row["EQUIPO"]

    lista_skts = [
        row[col]
        for col in columnas_skt
        if row[col] != "" and row[col] != "NAN"
    ]

    lista_skts = list(dict.fromkeys(lista_skts))  # elimina duplicados
    mapa_equipo_skt[equipo] = lista_skts

print("Relaciones cargadas:", len(mapa_equipo_skt))

# ==========================================
# INDEXAR PDFs BASE
# ==========================================

mapa_base = {}

for archivo in os.listdir(carpeta_base):
    if archivo.lower().endswith(".pdf"):
        nombre = os.path.splitext(archivo)[0].upper()
        mapa_base[nombre] = os.path.join(carpeta_base, archivo)

print("Planos SKT encontrados:", len(mapa_base))

# ==========================================
# VER PDFs EN CARPETA FC
# ==========================================

print("\nPDFs encontrados en carpeta FC:")
for f in os.listdir(carpeta_pdfs):
    print(" -", f)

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

    print("\n==============================")
    print("Procesando:", archivo_fc)

    # --------------------------------------
    # buscar equipo en nombre del PDF
    # --------------------------------------

    equipo_encontrado = None

    for equipo in mapa_equipo_skt:
        if equipo in nombre_fc:
            equipo_encontrado = equipo
            break

    if not equipo_encontrado:
        print("❌ No se encontró equipo en nombre")
        errores += 1
        continue

    print("Equipo detectado:", equipo_encontrado)

    # --------------------------------------
    # buscar SKT asociados
    # --------------------------------------

    lista_skts = mapa_equipo_skt[equipo_encontrado]
    print("SKT del Excel:", lista_skts)

    rutas_base = []

    for skt in lista_skts:

        encontrado = False

        for clave_pdf, ruta_pdf in mapa_base.items():
            if skt in clave_pdf:
                print("✔ SKT encontrado:", skt)
                rutas_base.append(ruta_pdf)
                encontrado = True
                break

        if not encontrado:
            print("❌ No existe PDF para SKT:", skt)

    if not rutas_base:
        print("❌ No hay planos SKT válidos")
        errores += 1
        continue

    try:
        # ======================================
        # COMBINAR PDFs
        # ======================================

        writer = PdfWriter()
        reader_fc = PdfReader(ruta_fc)

        print("Páginas FC:", len(reader_fc.pages))

        # clona FC
        writer.clone_document_from_reader(reader_fc)

        # agrega planos SKT
        paginas_agregadas = 0

        for ruta_base in rutas_base:
            reader_base = PdfReader(ruta_base)
            print(
                "Agregando:",
                os.path.basename(ruta_base),
                "→ páginas:", len(reader_base.pages)
            )

            for page in reader_base.pages:
                writer.add_page(page)
                paginas_agregadas += 1

        print("Total páginas agregadas:", paginas_agregadas)

        # guardar
        salida_path = os.path.join(output_folder, archivo_fc)

        with open(salida_path, "wb") as f:
            writer.write(f)

        print("✅ PDF combinado guardado")
        procesados += 1

    except Exception as e:
        print("❌ Error:", e)
        errores += 1

# ==========================================
# RESUMEN
# ==========================================

print("\n======================")
print("Proceso terminado")
print("Procesados:", procesados)
print("Errores:", errores)
print("Salida en:", output_folder)