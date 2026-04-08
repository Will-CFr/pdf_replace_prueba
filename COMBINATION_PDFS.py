import os
from pypdf import PdfWriter

# ===== RUTAS =====

pdf_base = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC15-VF-ARRANQUE\31410-PC-TS-015 FORMATO DE PRUEBA DE ARRANQUE DE VENTILACIÓN MECÁNICA.pdf" # PDF que se va a agregar al inicio de cada PDF en la carpeta

carpeta_pdfs = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC15-VF-ARRANQUE\P0_P8\P6ALP8"

# PDFs a combinar (NO deben estar abiertos) 
#carpeta_pdfs = input("Ingrese la ruta de la carpeta con los PDFs a combinar: ")  # Ventana para seleccionar carpeta
#La carpeta de salida es la misma para sobrescribir, pero se recomienda hacer una copia de seguridad antes por si acaso.
Save_carpeta_F = False # True = sobreescribir \ False = crear carpeta nueva "COMBINADOS" dentro de la carpeta de los PDFs a combinar
nombre_salida = "COMBINADOS"
output_folder = os.path.join(carpeta_pdfs, nombre_salida)
os.makedirs(output_folder, exist_ok=True)

# ===== PROCESO =====

for archivo in os.listdir(carpeta_pdfs):
    
    if archivo.lower().endswith(".pdf"): # Solo procesa archivos PDF y evita otros archivos que puedan estar en la carpeta
        
        ruta_pdf_actual = os.path.join(carpeta_pdfs, archivo)    
        
        #Decidir donde guardar el PDF combinado
        if Save_carpeta_F:
            ruta_salida = os.path.join(carpeta_pdfs, archivo)  # Sobrescribe el PDF original
        else:
            ruta_salida = os.path.join(output_folder, archivo)

        writer = PdfWriter()

        # 🔹 Agrega primero el PDF base si quiero cambiar el orden primero coloc la ruta y luego pdf base
        
        writer.append(pdf_base)
        
        # 🔹 Luego agrega el PDF FC
        writer.append(ruta_pdf_actual)

        # 🔹 Guarda (sobrescribe)
        with open(ruta_salida, "wb") as salida:
            writer.write(salida)

        print(f"Combinado correctamente: {archivo}")

print("Proceso terminado.")