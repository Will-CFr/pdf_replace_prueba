import os
import pandas as pd
from pypdf import PdfWriter, PdfReader

excel_path = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC15-VF-ARRANQUE\ARR_VF.xlsx"
sheet_name = "ARR"
carpeta_pdfs = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC15-VF-ARRANQUE\P0_P8\P6ALP8"
carpeta_base = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PLANOS_APROBADOS\Almacenados"

# CARPETA DE PDFS: Donde se generan los combinado en una nueva carpeta claro está
# CARPETA BASE: (lo que se va a agregar al final de cada PDF) ES LA CARPETA DE PUBLICADOS O SKT 


output_folder = os.path.join(carpeta_pdfs, "COMBINADOS")
os.makedirs(output_folder, exist_ok=True)

# nota.- para corregir los campos de los formularios cuando estan en varios páginas este da error tenerlo en cuenta. 

# ==========================================
# LEER EXCEL
# ==========================================

df = pd.read_excel(excel_path, sheet_name=sheet_name)
df.columns = df.columns.str.strip().str.upper()

#prefijo_skt = "SKT" # nombre del encabezado de las columnas que contienen los códigos de los PDFs base (SKT)
columnas_validas = ["SKT"] # lista de encabezados de las columnas que contienen los códigos de los PDFs base (SKT)["SKT", "SKT2", "SKT3"] 
columnas_skt = [col for col in columnas_validas if col in df.columns] # filtra las columnas que realmente existen en el Excel para evitar errores si alguna no está presente
#esto era antes cuando columnas_SKT = "SKT" era un string y se buscaba con startswith, ahora se define directamente la lista de columnas válidas
#columnas_skt = [col for col in df.columns if col.startswith(columnas_skt)] # Obtiene todos los encabezados que comienzan con "SKT"

# Validación básica
if "EQUIPO" not in df.columns or not columnas_skt:
    raise ValueError(f"El Excel debe tener columna EQUIPO y al menos una {columnas_skt}") #caso diferente a print

# limpiar valores
df["EQUIPO"] = df["EQUIPO"].apply(lambda x: str(x).strip().upper() if pd.notna(x) else "")

# limpiar columnas SKT
for col in columnas_skt:
    df[col] = df[col].apply(lambda x: str(x).strip().upper() if pd.notna(x) else "")
#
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

    mapa_equipo_skt[equipo] = list(dict.fromkeys(lista_skts))

# ==========================================
# INDEXAR PDFs BASE
# ==========================================

mapa_base = {
    os.path.splitext(f)[0].upper(): os.path.join(carpeta_base, f)
    for f in os.listdir(carpeta_base)
    if f.lower().endswith(".pdf") # CUIDADO CON .1.PDF O NOMBRES SIMILARES QUE PUEDEN CAUSAR PROBLEMAS SI SE QUITAN LOS PUNTOS ANTES DE LA EXTENSIÓN
}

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

    # buscar equipo en nombre
    equipo_encontrado = next(
        (equipo for equipo in mapa_equipo_skt if equipo in nombre_fc),
        None
    )

    if not equipo_encontrado:
        continue

    lista_skts = mapa_equipo_skt[equipo_encontrado]

    rutas_base = [
        ruta_pdf
        for skt in lista_skts
        for clave_pdf, ruta_pdf in mapa_base.items()
        if skt in clave_pdf
    ]

    if not rutas_base:
        continue

    try:
        writer = PdfWriter()

        # agregar FC
        reader_fc = PdfReader(ruta_fc)
        writer.clone_document_from_reader(reader_fc)

        # agregar SKT
        skt_usados = []
        for ruta_base in rutas_base:
            writer.append(ruta_base)
            # write.append no rompe formularios  
            #reader_base = PdfReader(ruta_base)
            #for page in reader_base.pages:
             #   writer.add_page(page)
            skt_usados.append(os.path.basename(ruta_base))

        # guardar
        salida_path = os.path.join(output_folder, archivo_fc)
        with open(salida_path, "wb") as f:
            writer.write(f)

        # ===== SALIDA MINIMA =====
        print(f"Procesado: {archivo_fc}")
        print(f"SKT: {', '.join(skt_usados)}")

        procesados += 1

    except:
        errores += 1

# ==========================================
# RESUMEN FINAL
# ==========================================

print("Proceso terminado")
print("Procesados:", procesados)
print("Errores:", errores)