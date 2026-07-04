
import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import datetime
from database import guardar_evidencia, cargar_evidencias
from utils import limpiar_nombre_archivo

st.set_page_config(page_title="Carga de Evidencias", page_icon="📎", layout="wide")
st.title("📎 Carga de documentos sustentatorios")
st.write("Sube archivos como vigencia de poder, RUC, contrato de explotación, IGAFOM, planos, declaración jurada arqueológica, CIRAS o expediente técnico.")

df_req = pd.read_csv(Path("data/matriz_requisitos_oficial.csv"))

st.header("1. Datos de identificación")
col1, col2 = st.columns(2)
with col1:
    productor = st.text_input("Productor o representante")
    unidad = st.text_input("Unidad minera")
with col2:
    opciones_req = [f"{r.codigo} | {r.requisito}" for r in df_req.itertuples()]
    requisito_sel = st.selectbox("Requisito asociado", opciones_req)
    tipo_doc = st.selectbox("Tipo de documento", [
        "RUC",
        "Vigencia de poder",
        "DNI / representación legal",
        "Contrato de explotación",
        "Contrato de cesión",
        "Autorización de terreno superficial",
        "IGAFOM Correctivo",
        "IGAFOM Preventivo",
        "Resolución IGAFOM",
        "Plano / coordenadas",
        "Declaración Jurada de Inexistencia de Restos Arqueológicos",
        "CIRAS",
        "Expediente Técnico",
        "ANA",
        "SUCAMEC",
        "Seguridad minera",
        "Otro"
    ])

observacion = st.text_area("Observación del documento", height=80)

st.header("2. Cargar archivo")
archivo = st.file_uploader(
    "Selecciona un archivo",
    type=["pdf", "png", "jpg", "jpeg", "docx", "xlsx", "xls", "csv", "txt"]
)

if archivo is not None:
    st.write(f"Archivo seleccionado: **{archivo.name}**")
    st.write(f"Tamaño: **{round(archivo.size/1024, 2)} KB**")

if st.button("Guardar evidencia"):
    if productor.strip() == "" or unidad.strip() == "":
        st.error("Ingresa productor y unidad minera.")
    elif archivo is None:
        st.error("Debes seleccionar un archivo.")
    else:
        codigo = requisito_sel.split(" | ")[0]
        requisito = requisito_sel.split(" | ", 1)[1]
        carpeta = Path("data/evidencias") / limpiar_nombre_archivo(unidad)
        carpeta.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        nombre_limpio = limpiar_nombre_archivo(archivo.name)
        nombre_guardado = f"{timestamp}_{codigo}_{nombre_limpio}"
        ruta = carpeta / nombre_guardado

        with open(ruta, "wb") as f:
            f.write(archivo.getbuffer())

        guardar_evidencia((
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            productor,
            unidad,
            codigo,
            requisito,
            tipo_doc,
            archivo.name,
            str(ruta),
            observacion
        ))

        st.success("Evidencia guardada correctamente.")
        st.info(f"Ruta local: {ruta}")

st.divider()
st.header("3. Evidencias registradas")
df_e = cargar_evidencias()
if df_e.empty:
    st.info("Aún no hay evidencias registradas.")
else:
    st.dataframe(df_e, use_container_width=True)
