import os
import pandas as pd
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, BooleanObject

# =====================================================
# DETECTAR VALOR REAL DEL CHECKBOX DESDE /AP
# =====================================================

def obtener_valor_checkbox(field_obj):
    """Obtiene el valor válido para marcar checkbox leyendo /AP"""

    if "/AP" not in field_obj:
        return None

    ap = field_obj["/AP"]

    if "/N" not in ap:
        return None

    estados = ap["/N"].keys()

    for estado in estados:
        nombre = str(estado).replace("/", "")
        if nombre != "Off":
            return nombre

    return None

# =====================================================
# MAPEAR CHECKBOX AUTOMATICAMENTE
# =====================================================

def mapear_checkboxes(writer, datos):
    """Marca checkbox usando su valor real"""

    if "/AcroForm" not in writer._root_object:
        return

    form = writer._root_object["/AcroForm"]

    if "/Fields" not in form:
        return

    for field in form["/Fields"]:
        field_obj = field.get_object()

        if "/T" not in field_obj:
            continue

        nombre = field_obj["/T"]

        if nombre not in datos:
            continue

        if field_obj.get("/FT") != "/Btn":
            continue

        valor_excel = datos[nombre]

        # detectar valor válido del checkbox
        valor_real = obtener_valor_checkbox(field_obj)

        if valor_excel == "SI" and valor_real:
            field_obj.update({
                NameObject("/V"): NameObject(f"/{valor_real}")
            })
        else:
            field_obj.update({
                NameObject("/V"): NameObject("/Off")
            })

# ===============================
# RUTAS
# ===============================


excel_path = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC16-FC-ARRANQUE\ARR_FC_DATOS.xlsx"
sheets = ["UBICACIÓN", "DIMESIONES", "SEC", "VELOCIDAD MEDIDA", "CAUDAL_MEDIDO", "CAUDAL_ESPERADO", "V_I","ITEM"]
carpeta_pdfs = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC16-FC-ARRANQUE\P0\COMBINADOS"

#carpeta_pdfs = input("Introduce la ruta de la carpeta con los PDFs a modificar: ")

SOBREESCRIBIR = True # True = sobreescribir \ False = crear carpeta nueva "LLENADOS" dentro de la carpeta de los PDFs a modificar
if not SOBREESCRIBIR:
    carpeta_salida = os.path.join(carpeta_pdfs, "LLENADOS")
    if not os.path.exists(carpeta_salida):
        os.makedirs(carpeta_salida)


# ===============================
# LEER EXCEL
# ===============================

# ===============================
# LEER TODAS LAS HOJAS Y UNIR
# ===============================

excel_data = pd.read_excel(excel_path, sheet_name=None)

df_total = pd.DataFrame()

for sheet_name, df in excel_data.items():

    print(f"Leyendo hoja: {sheet_name}")

    df = df[df["EQUIPO"].notna()]
    df_total = pd.concat([df_total, df], ignore_index=True)

# ===============================
# LISTA PDFs (UNA SOLA VEZ)
# ===============================

pdf_files = {
    file: os.path.join(carpeta_pdfs, file)
    for file in os.listdir(carpeta_pdfs)
    if file.lower().endswith(".pdf")
}

# ===============================
# AGRUPAR POR EQUIPO
# ===============================

for equipo, grupo in df_total.groupby("EQUIPO"):

    equipo = str(equipo).strip()

    archivo_encontrado = None
    for file in pdf_files:
        if equipo in file:
            archivo_encontrado = file
            break

    if not archivo_encontrado:
        print(f"No se encontró PDF para: {equipo}")
        continue

    input_pdf = pdf_files[archivo_encontrado]

    reader = PdfReader(input_pdf)
    writer = PdfWriter()
    writer.append(reader)

    writer._root_object.update({
        NameObject("/NeedAppearances"): BooleanObject(True)
    })

    # ===============================
    # UNIR DATOS DE TODAS LAS HOJAS
    # ===============================
    datos = {}

    for _, row in grupo.iterrows():
        for col in grupo.columns:
            valor = row[col]

            if pd.notna(valor):

                if isinstance(valor, pd.Timestamp):
                    datos[col] = valor.strftime("%d/%m/%Y")

                elif str(valor).strip().upper() in ["SI", "NO"]:
                    datos[col] = str(valor).strip().upper()

                elif isinstance(valor, float) and valor.is_integer():
                    datos[col] = str(int(valor))  # 🔥 aquí está la clave

                else:
                    datos[col] = str(valor)

    # ===============================
    # LLENAR PDF UNA SOLA VEZ
    # ===============================
    for page in writer.pages:
        if "/Annots" in page:
            writer.update_page_form_field_values(page, datos)

    mapear_checkboxes(writer, datos)

    #output_pdf = input_pdf.replace(".pdf", "_COMPLETO.pdf")
    nombre_archivo = os.path.basename(input_pdf)
    if SOBREESCRIBIR:
        output_pdf = input_pdf  # Sobrescribe el PDF original
    else:
        output_pdf = os.path.join(carpeta_salida, nombre_archivo)
        
    with open(output_pdf, "wb") as f:
        writer.write(f)

    print(f"PDF generado: {output_pdf}")

print("\nProceso terminado ✅")