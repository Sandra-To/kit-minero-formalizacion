
import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import datetime
from database import guardar_ruta
from utils import peso_categoria, estado_puntos, icono_estado, estado_general

st.set_page_config(page_title="Ruta Inteligente", page_icon="📌", layout="wide")
st.title("📌 Ruta Inteligente de Formalización")

df_base = pd.read_csv(Path("data/matriz_requisitos_oficial.csv"))

st.header("1. Datos")
col1, col2 = st.columns(2)
with col1:
    productor = st.text_input("Productor o representante")
    unidad = st.text_input("Unidad minera")
    region = st.selectbox("Región", ["Arequipa","Puno","Madre de Dios","Apurímac","Cusco","Ayacucho","Otra"])
with col2:
    usa_agua = st.radio("¿Usa agua?", ["Sí","No"], horizontal=True)
    usa_explosivos = st.radio("¿Usa explosivos?", ["Sí","No"], horizontal=True)

st.header("2. Requisitos")
df = df_base.copy()
if usa_agua == "No":
    df.loc[df["modulo"].eq("Agua y ANA"), "aplica_en_software"] = "No"
if usa_explosivos == "No":
    df.loc[df["modulo"].eq("Explosivos"), "aplica_en_software"] = "No"

resultados, pendientes = [], []
puntaje, peso_total = 0.0, 0.0

for modulo in df["modulo"].unique():
    st.subheader(f"📂 {modulo}")
    for _, row in df[df["modulo"] == modulo].iterrows():
        peso = peso_categoria(row["categoria"])
        sugerido = "No aplica" if row["aplica_en_software"] == "No" else "No cumple"
        with st.expander(f"{row['codigo']} | {row['requisito']}"):
            st.write(f"**Entidad:** {row['entidad']}")
            st.write(f"**Documento:** {row['documento_evidencia']}")
            st.write(f"**Base referencial:** {row['base_legal_referencial']}")
            st.write(f"**Recomendación:** {row['recomendacion']}")
            opciones = ["Cumple","En trámite","No cumple","No aplica"]
            estado = st.radio("Estado", opciones, index=opciones.index(sugerido), horizontal=True, key=row["codigo"])
            comentario = st.text_input("Comentario/evidencia", key=f"ev_{row['codigo']}")
        puntos = estado_puntos(estado, peso)
        if puntos is not None:
            puntaje += puntos
            peso_total += peso
        if estado in ["No cumple","En trámite"]:
            pendientes.append(row["requisito"])
        resultados.append({
            "Código": row["codigo"], "Módulo": row["modulo"], "Requisito": row["requisito"],
            "Entidad": row["entidad"], "Categoría": row["categoria"], "Peso": peso,
            "Estado": icono_estado(estado), "Puntaje": "" if puntos is None else round(puntos,2),
            "Comentario": comentario, "Recomendación": row["recomendacion"]
        })

avance = round((puntaje / peso_total) * 100, 2) if peso_total else 0
estado = estado_general(avance)
df_res = pd.DataFrame(resultados)

st.divider()
st.header("3. Resultado")
c1,c2,c3 = st.columns(3)
c1.metric("Avance", f"{avance}%")
c2.metric("Peso aplicable", f"{peso_total:.1f}")
c3.metric("Estado", estado.split(" - ")[0])
st.progress(int(avance))

diag = f"La operación presenta un avance estimado de {avance:.2f} %. Pendientes principales: {', '.join(pendientes[:8]) if pendientes else 'sin pendientes críticos registrados'}."
st.write(diag)
st.dataframe(df_res, use_container_width=True)

if st.button("Guardar ruta"):
    if productor.strip() == "" or unidad.strip() == "":
        st.error("Ingresa productor y unidad minera.")
    else:
        guardar_ruta((datetime.now().strftime("%Y-%m-%d %H:%M:%S"), productor, unidad, region, avance, estado, diag, ", ".join(pendientes), df_res.to_string(index=False)))
        st.success("Ruta guardada correctamente.")
