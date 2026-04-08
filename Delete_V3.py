#ES LA QUE ESTOY USANDO COMUNMENTE PARA ELIMINAR PÁGINAS DE LOS PDF SIN ERRORES EN EL FORMULARIO
import os
from pypdf import PdfReader, PdfWriter
from tkinter import Tk, filedialog #Para seleccionar carpeta con ventana emergente
#carpeta = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC11-REJILLAS_DIFUSORES\PISO5_FC" # Colocar la ruta de la carpeta.
carpeta = input("Ingrese la ruta de la carpeta con los PDFs: ")
pagina = int(input("Ingrese el número de página a eliminar (ejemplo: 3): "))-1  # Restar 1 para índice basado en 0
#root = Tk(); root.withdraw(); carpeta = filedialog.askdirectory(title="Selecciona la carpeta con las pgnas a eliminar de los PDFs")  #Ventana para seleccionar carpeta

if not carpeta:
    print("No se seleccionó ninguna carpeta.")
    exit()
#-----------------------------------
# RECORRER LOS PDF
#-----------------------------------
for archivo in os.listdir(carpeta):
    if archivo.lower().endswith(".pdf"):
        #Ruta completa del PDF
        ruta_pdf = os.path.join(carpeta, archivo)
        # que hace reader = PdfReader(ruta_pdf) y writer = PdfWriter() en este contexto?
        # reader = PdfReader(ruta_pdf) carga el PDF existente para leer su contenido, mientras que 
        # writer = PdfWriter() crea un nuevo objeto para escribir el PDF modificado. En este caso, 
        # se utiliza reader para acceder a las páginas del PDF original y writer para crear un nuevo PDF sin la página eliminada.
        reader = PdfReader(ruta_pdf)
        writer = PdfWriter()

        # 👇 Clonar TODO el documento (formularios incluidos)
        writer.clone_document_from_reader(reader)

        if len(writer.pages) >= 2:
            #Eliminar la página 1 (índice 0) o la página 3 (índice 2) según lo que se necesite
            writer.remove_page(pagina)  
            
             # Guardar el PDF modificado (sobrescribe el original)
            with open(ruta_pdf, "wb") as f:
                writer.write(f)

            print(f"Procesado correctamente: {archivo}")