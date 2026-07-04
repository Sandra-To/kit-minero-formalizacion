
import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Matriz Oficial", page_icon="📚", layout="wide")
st.title("📚 Matriz oficial del prototipo")
df = pd.read_csv(Path("data/matriz_requisitos_oficial.csv"))
st.dataframe(df, use_container_width=True)
