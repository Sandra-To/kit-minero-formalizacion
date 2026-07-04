
import io
import re
import pandas as pd

PESOS = {
    "Base":5, "Administrativo":2, "Derecho minero":7, "Terreno":7,
    "Ambiental":7, "Crítico":10, "Patrimonio":6, "Técnico":5,
    "Final":10, "Agua":4, "Explosivos":3, "Seguridad":3
}

def peso_categoria(cat):
    return PESOS.get(cat, 3)

def estado_puntos(estado, peso):
    if estado == "Cumple":
        return float(peso)
    if estado == "En trámite":
        return float(peso) * 0.5
    if estado == "No aplica":
        return None
    return 0.0

def icono_estado(estado):
    return {"Cumple":"✅ Cumple","En trámite":"🟡 En trámite","No cumple":"❌ No cumple","No aplica":"⚪ No aplica"}[estado]

def estado_general(avance):
    if avance >= 85:
        return "Verde - Muy avanzado"
    if avance >= 65:
        return "Amarillo - Avance medio"
    if avance >= 40:
        return "Naranja - Avance bajo"
    return "Rojo - Requiere asistencia prioritaria"

def exportar_excel(diccionario):
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        for nombre, df in diccionario.items():
            df.to_excel(writer, index=False, sheet_name=nombre[:31])
    return buffer.getvalue()

def limpiar_nombre_archivo(nombre):
    nombre = nombre.replace(" ", "_")
    nombre = re.sub(r"[^A-Za-z0-9_.-]", "", nombre)
    return nombre[:120]
