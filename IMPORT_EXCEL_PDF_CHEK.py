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


excel_path = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC15-VF-ARRANQUE\ARR_VF.xlsx"
sheet_name = "ARR"
carpeta_pdfs = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC15-VF-ARRANQUE\P0_P8\P6ALP8\COMBINADOS"


#carpeta_pdfs = input("Introduce la ruta de la carpeta con los PDFs a modificar: ")

# ===============================
# LEER EXCEL
# ===============================
df = pd.read_excel(
    excel_path,
    sheet_name=sheet_name,
    converters={"SERIE": lambda x: str(x)}
)

df = pd.read_excel(excel_path, sheet_name=sheet_name)
df = df[df["EQUIPO"].notna()]

# ===============================
# LISTA PDFs
# ===============================

pdf_files = {
    file: os.path.join(carpeta_pdfs, file)
    for file in os.listdir(carpeta_pdfs)
    if file.lower().endswith(".pdf")
}

# ===============================
# PROCESO
# ===============================

for index, row in df.iterrows():

    equipo = str(row["EQUIPO"]).strip()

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

    # preparar datos (guardar SI/NO tal cual)
    datos = {}
    for col in df.columns:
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
            #else:
                #datos[col] = str(valor)

    # llenar texto
    for page in writer.pages:
        if "/Annots" in page: # Solo intentar actualizar campos en páginas que tengan anotaciones
            writer.update_page_form_field_values(page, datos)

    # marcar checkbox correctamente
    mapear_checkboxes(writer, datos)

    # guardar
    with open(input_pdf, "wb") as f:
        writer.write(f)

    print(f"PDF sobrescrito: {archivo_encontrado}")

print("Proceso terminado ✅")