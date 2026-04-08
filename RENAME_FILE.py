#vamoa a cambiar el nombre de la carpeta a procesar por una ventana de input para que sea mas dinamico y no haya que editar el codigo cada vez.
import os


#ruta = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC16-FC-ARRANQUE\P1_P2\FC_CULMINADO\Modificados"
ruta = input("Introduce la ruta de la carpeta con los PDFs a renombrar: ")
#ruta = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC16-FC-ARRANQUE\P3\PLANO_ACTUALIZADO_R1"
old_text = "31410-PC-TS-011 PROTOCOLO DE INSPECCIÓN DE REJILLAS Y DIFUSORES REV0"
#old_text = input("Ingrese el texto a reemplazar en los nombres de los archivos: ")
#new_text = input("Ingrese el nuevo texto para reemplazar: ")
new_text = "31410-PC-TS-015 FORMATO DE PRUEBA DE ARRANQUE DE VENTILACIÓN MECÁNICA"

# tengo que recorrer los archivos de la carpeta y renombrarlos uno por uno, cambiando el texto viejo por el nuevo en el nombre del archivo.
contador = 0
for archivo in os.listdir(ruta): #os.listdir(ruta) me devuelve una lista con los nombres de los archivos en la carpeta, entonces puedo recorrer esa lista con un for.
    if archivo.lower().endswith(".pdf"):
        new_name = archivo.replace(old_text, new_text)
        
        if archivo != new_name:
            old_path = os.path.join(ruta, archivo)
            new_path = os.path.join(ruta, new_name)
            
            os.rename(old_path, new_path)
            
            print(f"Renombrado: {archivo} → {new_name}")
            contador += 1
            
print(f"\nTotal de archivos renombrados: {contador}")

