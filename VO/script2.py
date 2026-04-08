from pypdf import PdfReader, PdfWriter

entrada = "IC-S-04.pdf"
salida = "IC-S-04_lleno.pdf"

reader = PdfReader(entrada)
writer = PdfWriter()

# ⭐ IMPORTANTE: esto copia el formulario interno (AcroForm)
writer.append(reader)

# datos a llenar (usa nombres reales de campos)
datos = {
    "REGISTRO": "HVAC.01-082",
    "EQUIPO": "IC-S-04",
    "MODELO": "SQ-160"
}

# llenar campos en todas las páginas
for page in writer.pages:
    writer.update_page_form_field_values(page, datos)

# guardar PDF
with open(salida, "wb") as f:
    writer.write(f)

print("PDF llenado correctamente")