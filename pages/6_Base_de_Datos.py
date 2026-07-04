
import streamlit as st
from database import cargar_rutas, cargar_igafom, cargar_evidencias
from utils import exportar_excel

st.set_page_config(page_title="Base de datos", page_icon="🗄️", layout="wide")
st.title("🗄️ Base de datos")

df_r = cargar_rutas()
df_i = cargar_igafom()
df_e = cargar_evidencias()

st.subheader("Rutas")
st.dataframe(df_r, use_container_width=True)

st.subheader("IGAFOM")
st.dataframe(df_i, use_container_width=True)

st.subheader("Evidencias")
st.dataframe(df_e, use_container_width=True)

excel = exportar_excel({"Rutas": df_r, "IGAFOM": df_i, "Evidencias": df_e})
st.download_button("Descargar Excel", excel, "kit_minero_final_evidencias.xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
