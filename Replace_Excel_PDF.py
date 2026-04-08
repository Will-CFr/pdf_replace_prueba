import os
import pandas as pd
import fitz  # PyMuPDF

# ==========================================
# RUTAS
# ==========================================

excel_path = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\GUÍAS & FICHAS\Universidad de Lima - Cuadro de Fan coils - CALIDAD.xlsx"
sheet_name = "P3"

carpeta_base = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PLANOS_APROBADOS\PISO3-PUBLICADO"

carpeta_pdfs = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC15-FC-ARRANQUE\P3"

output_folder = os.path.join(carpeta_pdfs, "REEMPLAZADOS")
os.makedirs(output_folder, exist_ok=True)

# ==========================================
# LEER EXCEL
# ==========================================

df = pd.read_excel(excel_path, sheet_name=sheet_name)
df.columns = df.columns.str.strip().str.upper()

columnas_skt = [col for col in df.columns if col.startswith("SKT")]

df["EQUIPO"] = df["EQUIPO"].apply(lambda x: str(x).strip().upper() if pd.notna(x) else "")

for col in columnas_skt:
    df[col] = df[col].apply(lambda x: str(x).strip().upper() if pd.notna(x) else "")

# ==========================================
# MAPA EQUIPO → SKT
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
# INDEXAR PLANOS BASE
# ==========================================

mapa_base = {
    os.path.splitext(f)[0].upper(): os.path.join(carpeta_base, f)
    for f in os.listdir(carpeta_base)
    if f.lower().endswith(".pdf")
}

# ==========================================
# PROCESAR PROTOCOLOS
# ==========================================

procesados = 0

for archivo_fc in os.listdir(carpeta_pdfs):

    if not archivo_fc.lower().endswith(".pdf"):
        continue

    ruta_fc = os.path.join(carpeta_pdfs, archivo_fc)
    nombre_fc = archivo_fc.upper()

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

    # usar el primer SKT encontrado
    plano_skt = rutas_base[0]

    try:

        doc = fitz.open(ruta_fc)
        overlay = fitz.open(plano_skt)

        if len(doc) >= 3:

            pagina = doc.load_page(3) # índice basado en 0, por lo que 2 = página 3
            rect = pagina.rect

            pagina.clean_contents()
            pagina.show_pdf_page(rect, overlay, 0)

        salida = os.path.join(output_folder, archivo_fc)

        doc.save(salida, garbage=4, deflate=True)

        doc.close()

        print(f"Procesado: {archivo_fc}")
        print(f"Plano usado: {os.path.basename(plano_skt)}")

        procesados += 1

    except Exception as e:
        print("Error:", archivo_fc, e)

print("Proceso terminado")
print("Procesados:", procesados)