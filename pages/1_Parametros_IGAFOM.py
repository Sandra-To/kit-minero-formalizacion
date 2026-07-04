
import streamlit as st
from datetime import datetime
from database import guardar_igafom

st.set_page_config(page_title="Parámetros IGAFOM", page_icon="🌿", layout="wide")
st.title("🌿 Parámetros específicos del IGAFOM")
st.write("Valida coherencia técnica del IGAFOM: producción, área declarada, bocamina, componentes y medidas ambientales.")

st.header("1. Datos generales")
col1, col2 = st.columns(2)
with col1:
    productor = st.text_input("Nombre del productor o representante")
    unidad = st.text_input("Unidad minera")
    tipo_igafom = st.selectbox("Tipo de IGAFOM", ["Correctivo", "Preventivo", "Correctivo y Preventivo"])
with col2:
    unidad_prod = st.selectbox("Unidad de producción", ["TM", "m³", "g", "kg"])
    prod_diaria = st.number_input("Producción diaria declarada", min_value=0.0, step=1.0)
    prod_mensual = st.number_input("Producción mensual estimada", min_value=0.0, step=1.0)

st.header("2. Área de actividad minera declarada")
col3, col4 = st.columns(2)
with col3:
    area_igafom = st.number_input("Área declarada en IGAFOM", min_value=0.0, step=0.1)
    unidad_area = st.selectbox("Unidad de área", ["ha", "m²"])
    coords = st.radio("¿El IGAFOM tiene coordenadas completas del polígono?", ["Sí", "No"], horizontal=True)
with col4:
    bocamina = st.radio("¿La bocamina está dentro del área de actividad declarada en el IGAFOM?", ["Sí", "No", "No aplica"], horizontal=True)
    componentes = st.radio("¿Los componentes principales y auxiliares están dentro del polígono IGAFOM?", ["Sí", "No", "Parcial", "No aplica"], horizontal=True)

st.header("3. Componentes ambientales declarados")
agua = st.radio("¿Se declaró manejo de agua, escorrentía o efluentes?", ["Sí", "No", "No aplica"], horizontal=True)
residuos = st.radio("¿Se declaró manejo de residuos sólidos y peligrosos?", ["Sí", "No"], horizontal=True)
relaves = st.radio("¿Se declaró manejo de relaves, lodos, botaderos o sedimentos?", ["Sí", "No", "No aplica"], horizontal=True)

st.divider()
st.header("4. Resultado de validación IGAFOM")

criterios = {
    "Producción diaria declarada": prod_diaria > 0,
    "Producción mensual declarada": prod_mensual > 0,
    "Área IGAFOM declarada": area_igafom > 0,
    "Coordenadas completas": coords == "Sí",
    "Bocamina dentro del área": bocamina in ["Sí", "No aplica"],
    "Componentes dentro del polígono": componentes in ["Sí", "No aplica"],
    "Manejo de agua declarado": agua in ["Sí", "No aplica"],
    "Manejo de residuos declarado": residuos == "Sí",
    "Manejo de relaves o botaderos declarado": relaves in ["Sí", "No aplica"]
}

cumple = sum(criterios.values())
total = len(criterios)
puntaje = round((cumple / total) * 100, 2)

c1, c2, c3 = st.columns(3)
c1.metric("Cumplimiento IGAFOM", f"{puntaje}%")
c2.metric("Criterios cumplidos", f"{cumple}/{total}")
c3.metric("Estado", "Adecuado" if puntaje >= 80 else "Revisar")

st.progress(int(puntaje))
observaciones = []

if bocamina == "No":
    st.error("La bocamina debe estar dentro del área de actividad minera declarada en el IGAFOM. Debe corregirse el polígono o regularizarse la ubicación declarada.")
    observaciones.append("La bocamina se encuentra fuera del área declarada en el IGAFOM.")

if componentes == "No":
    st.error("Los componentes principales y auxiliares deben estar dentro del polígono del área de actividad minera declarada.")
    observaciones.append("Existen componentes fuera del polígono IGAFOM.")

if componentes == "Parcial":
    st.warning("Algunos componentes están fuera del polígono IGAFOM. Se recomienda revisar planos, coordenadas y área efectiva.")
    observaciones.append("Componentes parcialmente fuera del polígono IGAFOM.")

if coords == "No":
    st.warning("El IGAFOM debe contar con coordenadas completas del área de actividad minera.")
    observaciones.append("Faltan coordenadas completas del área IGAFOM.")

if prod_diaria <= 0 or prod_mensual <= 0:
    st.warning("Debe registrarse producción diaria y mensual coherente con método de explotación y equipos.")
    observaciones.append("Producción no declarada o igual a cero.")

if agua == "No":
    st.warning("Si existe captación, escorrentía, aguas de mina o efluentes, debe declararse su manejo ambiental.")
    observaciones.append("No se declaró manejo de agua/efluentes.")

if residuos == "No":
    st.warning("Debe declararse manejo de residuos sólidos y peligrosos en el IGAFOM.")
    observaciones.append("No se declaró manejo de residuos.")

if relaves == "No":
    st.warning("Si existen relaves, lodos, botaderos o sedimentos, deben declararse y manejarse técnicamente.")
    observaciones.append("No se declaró manejo de relaves/botaderos.")

if not observaciones:
    st.success("Los parámetros básicos del IGAFOM presentan coherencia técnica inicial.")

diagnostico = "Validación IGAFOM: " + ("; ".join(observaciones) if observaciones else "sin observaciones críticas en los criterios evaluados.")

st.subheader("Diagnóstico automático")
st.write(diagnostico)

if st.button("Guardar parámetros IGAFOM"):
    if productor.strip() == "" or unidad.strip() == "":
        st.error("Ingresa productor y unidad minera.")
    else:
        guardar_igafom((
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            productor, unidad, tipo_igafom,
            prod_diaria, prod_mensual, unidad_prod,
            area_igafom, unidad_area,
            bocamina, componentes, coords,
            agua, residuos, relaves,
            puntaje, "Adecuado" if puntaje >= 80 else "Revisar", diagnostico
        ))
        st.success("Parámetros IGAFOM guardados correctamente.")
