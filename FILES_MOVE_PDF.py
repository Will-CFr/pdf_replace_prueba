import os
import shutil

# Ruta base donde están las carpetas PISO
ruta_base = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PLANOS_APROBADOS"

# Carpeta destino
ruta_destino = os.path.join(ruta_base, "Almacenados")

# Crear carpeta destino si no existe
os.makedirs(ruta_destino, exist_ok=True)

# Recorrer carpetas PISO
for carpeta in os.listdir(ruta_base):
    ruta_carpeta = os.path.join(ruta_base, carpeta)
    # Verificar que sea carpeta y empiece con PISO
    #if os.path.isdir(ruta_carpeta) and carpeta.upper().startswith("PISO"):
       # Listar SOLO archivos dentro (no subcarpetas)
    for archivo in os.listdir(ruta_carpeta):
        ruta_archivo = os.path.join(ruta_carpeta, archivo)

            # Verificar que sea archivo y PDF
        if os.path.isfile(ruta_archivo) and archivo.lower().endswith(".pdf"):
                
            destino = os.path.join(ruta_destino, archivo)

                # Copiar archivo
            shutil.copy2(ruta_archivo, destino)
            print(f"Copiado: {archivo}")

print("✅ Proceso terminado")