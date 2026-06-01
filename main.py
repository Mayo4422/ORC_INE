import cv2
import easyocr
import pandas as pd
import re
import os

reader = easyocr.Reader(['es'])

ruta = input("Ruta de la imagen: ")

if not os.path.exists(ruta):
    print("Imagen no encontrada")
    exit()

imagen = cv2.imread(ruta)

gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)

gris = cv2.resize(
    gris,
    None,
    fx=2,
    fy=2,
    interpolation=cv2.INTER_CUBIC
)

_, binaria = cv2.threshold(
    gris,
    150,
    255,
    cv2.THRESH_BINARY
)

resultado = reader.readtext(binaria)

texto = ""

for dato in resultado:
    texto += dato[1] + "\n"

print("\nTEXTO DETECTADO:\n")
print(texto)

curp = ""

patron_curp = r'[A-Z]{4}[0-9]{6}[HM][A-Z]{5}[A-Z0-9]{2}'

encontrado = re.search(
    patron_curp,
    texto
)

if encontrado:
    curp = encontrado.group()

rfc = ""

patron_rfc = r'[A-ZÑ&]{4}[0-9]{6}[A-Z0-9]{3}'

encontrado = re.search(
    patron_rfc,
    texto
)

if encontrado:
    rfc = encontrado.group()

fecha = ""

patron_fecha = r'\d{2}/\d{2}/\d{4}'

encontrado = re.search(
    patron_fecha,
    texto
)

if encontrado:
    fecha = encontrado.group()

cp = ""

patron_cp = r'\b\d{5}\b'

encontrado = re.search(
    patron_cp,
    texto
)

if encontrado:
    cp = encontrado.group()


lineas = texto.split("\n")

nombre = ""

for linea in lineas:
    if len(linea.split()) >= 3:
        nombre = linea
        break

print("\nRESULTADOS\n")

print("Nombre:", nombre)
print("CURP:", curp)
print("RFC:", rfc)
print("Nacimiento:", fecha)
print("CP:", cp)

datos = pd.DataFrame([{
    "Nombre": nombre,
    "CURP": curp,
    "RFC": rfc,
    "Nacimiento": fecha,
    "CP": cp
}])

archivo = "datos_ine.xlsx"

if os.path.exists(archivo):

    viejo = pd.read_excel(archivo)

    datos = pd.concat(
        [viejo, datos],
        ignore_index=True
    )

datos.to_excel(
    archivo,
    index=False
)

print("\nDatos guardados en datos_ine.xlsx")