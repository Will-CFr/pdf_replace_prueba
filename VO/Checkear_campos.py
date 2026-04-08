import os
from pypdf import PdfReader, PdfWriter
carpeta = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC06-DUCTOS\PISO2-VENT\PDF_MODIFICADOS\31410-PC-TS-006 PROTOCOLO DE INSPECCIÓN DE DUCTOS Rev1 EC-P2-01.pdf"

reader = PdfReader(carpeta)

archivo = reader.get_fields()

# si no encuentra el archivo

if not archivo:
    print("No se encontraron archivos PDF en la carpeta.")
else:
    print("Campos encontrados en el PDF:")
    for nombre, info in archivo.items():
        print(f"- {nombre}")
        
        #Tipo de campo
        tipo_campo = info.get("/FT")
        print(f"  Tipo de campo: {tipo_campo}")
        
        #Valor actual del campo
        valor_campo = info.get("/V")
        print(f"  Valor actual: {valor_campo}")
        
        #Otros estados del campo
        estados_campo = info.get("/States")
        if estados_campo:
            print(f"  Estados posibles: {estados_campo}")
                                