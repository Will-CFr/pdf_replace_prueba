import os

# Ruta de tu carpeta
carpeta = r"C:\Users\TERMO SISTEMAS\Desktop\PythonPDF\pdf_replace_prueba"

# Archivos
pdf = os.path.join(carpeta, "IC-S-04.pdf")
fdf_original = os.path.join(carpeta, "IC-S-04.fdf")
fdf_temp = os.path.join(carpeta, "IC-S-04_fix.fdf")

# Convertir ruta a formato compatible con FDF (usar /)
pdf = pdf.replace("\\", "/")

# Leer FDF original
with open(fdf_original, "r", encoding="latin-1") as f:
    contenido = f.read()

# Insertar o reemplazar la línea /F con la ruta del PDF
if "/F (" in contenido:
    import re
    contenido = re.sub(r"/F\s*\(.*?\)", f"/F ({pdf})", contenido)
else:
    contenido = contenido.replace("/FDF <<", f"/FDF <<\n/F ({pdf})")

# Guardar FDF corregido
with open(fdf_temp, "w", encoding="latin-1") as f:
    f.write(contenido)

print("Abriendo FDF corregido...")
os.startfile(fdf_temp)