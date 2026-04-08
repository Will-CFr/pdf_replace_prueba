import os
from pypdf import PdfReader, PdfWriter
from copy import deepcopy
from pypdf.generic import NameObject, TextStringObject, ArrayObject

carpeta = r"C:\Users\TERMO SISTEMAS\Desktop\Biblioteca 2025\PROTOCOLOS_CALIDAD\HVAC11-REJILLAS_DIFUSORES\PISO1_2\REFERENCIAS-2"

for archivo in os.listdir(carpeta):
    if archivo.lower().endswith(".pdf"):

        ruta_pdf = os.path.join(carpeta, archivo)
        print(f"Procesando: {archivo}")

        reader = PdfReader(ruta_pdf)
        writer = PdfWriter()

        # Copiar páginas completas (forma estable)
        writer.clone_document_from_reader(reader)

        if len(writer.pages) < 2:
            continue

        # ==================================================
        # 1️⃣ Renombrar campos de página 2 → #0
        # ==================================================
        pagina2 = writer.pages[1]

        if "/Annots" in pagina2:
            for annot in pagina2["/Annots"]:
                obj = annot.get_object()
                if "/T" in obj:
                    nombre = obj["/T"]
                    obj.update({
                        NameObject("/T"): TextStringObject(f"{nombre}#0")
                    })

        # ==================================================
        # 2️⃣ Duplicar página 2
        # ==================================================
        pagina_copia = deepcopy(pagina2)

        # ==================================================
        # 3️⃣ Limpiar campos del duplicado
        # ==================================================
        if "/Annots" in pagina_copia:
            nuevas_annots = ArrayObject()

            for annot in pagina_copia["/Annots"]:
                obj = deepcopy(annot.get_object())

                if "/T" in obj:
                    nombre_base = obj["/T"].replace("#0", "")
                    obj.update({
                        NameObject("/T"): TextStringObject(f"{nombre_base}#1")
                    })

                # Eliminar jerarquías
                if "/Parent" in obj:
                    del obj["/Parent"]
                if "/Kids" in obj:
                    del obj["/Kids"]
                if "/V" in obj:
                    del obj["/V"]

                nuevas_annots.append(writer._add_object(obj))

            pagina_copia[NameObject("/Annots")] = nuevas_annots

        writer.insert_page(pagina_copia, index=2)

        # ==================================================
        # Guardar
        # ==================================================
        with open(ruta_pdf, "wb") as f:
            writer.write(f)

        print("✅ Página duplicada correctamente\n")

print("🚀 Proceso terminado.")