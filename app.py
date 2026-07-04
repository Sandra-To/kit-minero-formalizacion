
import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="KIT MINERO FINAL", page_icon="⛏️", layout="wide")

st.markdown("""
<style>
.big-title {font-size:54px;font-weight:900;text-align:center;color:#F8FAFC;}
.subtitle {font-size:23px;text-align:center;color:#CBD5E1;}
.box {background-color:#0F172A;padding:24px;border-radius:18px;border-left:7px solid #38BDF8;}
.card {background-color:#1E293B;padding:22px;border-radius:18px;border:1px solid #334155;min-height:170px;}
</style>
""", unsafe_allow_html=True)

df = pd.read_csv(Path("data/matriz_requisitos_oficial.csv"))

st.markdown('<div class="big-title">⛏️ KIT MINERO</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Sistema Inteligente de Apoyo a la Formalización Minera</div>', unsafe_allow_html=True)

st.write("")
st.markdown("""
<div class="box">
<h3>Versión final con evidencias documentarias</h3>
<p>
Incluye ruta inteligente, parámetros IGAFOM, requisitos reales de formalización, patrimonio cultural,
expediente técnico, autorización final y carga de documentos sustentatorios.
</p>
<p>
Permite subir archivos como vigencia de poder, RUC, contrato de explotación, IGAFOM, planos, declaración jurada
de inexistencia de restos arqueológicos, CIRAS, expediente técnico u otras evidencias.
</p>
</div>
""", unsafe_allow_html=True)

st.write("")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Requisitos", len(df))
c2.metric("Módulos", df["modulo"].nunique())
c3.metric("Incluye", "Evidencias")
c4.metric("ODS", "6 - 9 - 13")

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("<div class='card'><h3>🌿 Parámetros IGAFOM</h3><p>Producción, área, bocamina, coordenadas y componentes.</p></div>", unsafe_allow_html=True)
with col2:
    st.markdown("<div class='card'><h3>📎 Evidencias</h3><p>Carga documentos por requisito y genera trazabilidad.</p></div>", unsafe_allow_html=True)
with col3:
    st.markdown("<div class='card'><h3>📌 Ruta inteligente</h3><p>Calcula avance y brechas de formalización.</p></div>", unsafe_allow_html=True)

st.info("Usa el menú lateral: Parámetros IGAFOM, Ruta Inteligente y Carga de Evidencias.")
