
import streamlit as st
from database import cargar_rutas, cargar_igafom, cargar_evidencias

st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")
st.title("📊 Dashboard")

df_r = cargar_rutas()
df_i = cargar_igafom()
df_e = cargar_evidencias()

c1, c2, c3 = st.columns(3)
c1.metric("Rutas guardadas", len(df_r))
c2.metric("IGAFOM guardados", len(df_i))
c3.metric("Evidencias cargadas", len(df_e))

tab1, tab2, tab3 = st.tabs(["Ruta", "IGAFOM", "Evidencias"])

with tab1:
    if df_r.empty:
        st.info("No hay rutas guardadas.")
    else:
        st.metric("Avance promedio", f"{df_r['avance'].mean():.2f}%")
        st.bar_chart(df_r[["unidad","avance"]].set_index("unidad"))
        st.dataframe(df_r, use_container_width=True)

with tab2:
    if df_i.empty:
        st.info("No hay parámetros IGAFOM guardados.")
    else:
        st.metric("Cumplimiento IGAFOM promedio", f"{df_i['puntaje'].mean():.2f}%")
        st.bar_chart(df_i[["unidad","puntaje"]].set_index("unidad"))
        st.dataframe(df_i, use_container_width=True)

with tab3:
    if df_e.empty:
        st.info("No hay evidencias cargadas.")
    else:
        st.dataframe(df_e, use_container_width=True)
