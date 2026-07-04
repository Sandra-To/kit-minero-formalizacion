
import sqlite3
import pandas as pd
from pathlib import Path

DB_PATH = Path("data") / "kit_minero_final.db"

def init_db():
    DB_PATH.parent.mkdir(exist_ok=True)
    Path("data/evidencias").mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS evaluaciones_ruta (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fecha TEXT, productor TEXT, unidad TEXT, region TEXT,
        avance REAL, estado TEXT, diagnostico TEXT, pendientes TEXT, matriz TEXT
    )
    """)
    c.execute("""
    CREATE TABLE IF NOT EXISTS parametros_igafom (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fecha TEXT, productor TEXT, unidad TEXT, tipo_igafom TEXT,
        produccion_diaria REAL, produccion_mensual REAL, unidad_produccion TEXT,
        area_igafom REAL, unidad_area TEXT,
        bocamina_dentro TEXT, componentes_dentro TEXT, coordenadas_completas TEXT,
        agua_declarada TEXT, residuos_declarados TEXT, relaves_declarados TEXT,
        puntaje REAL, estado TEXT, diagnostico TEXT
    )
    """)
    c.execute("""
    CREATE TABLE IF NOT EXISTS evidencias (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fecha TEXT, productor TEXT, unidad TEXT,
        codigo_requisito TEXT, requisito TEXT, tipo_documento TEXT,
        nombre_archivo TEXT, ruta_archivo TEXT, observacion TEXT
    )
    """)
    conn.commit()
    conn.close()

def guardar_ruta(data):
    init_db()
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
    INSERT INTO evaluaciones_ruta
    (fecha, productor, unidad, region, avance, estado, diagnostico, pendientes, matriz)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, data)
    conn.commit()
    conn.close()

def guardar_igafom(data):
    init_db()
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
    INSERT INTO parametros_igafom (
        fecha, productor, unidad, tipo_igafom,
        produccion_diaria, produccion_mensual, unidad_produccion,
        area_igafom, unidad_area,
        bocamina_dentro, componentes_dentro, coordenadas_completas,
        agua_declarada, residuos_declarados, relaves_declarados,
        puntaje, estado, diagnostico
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, data)
    conn.commit()
    conn.close()

def guardar_evidencia(data):
    init_db()
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
    INSERT INTO evidencias (
        fecha, productor, unidad, codigo_requisito, requisito, tipo_documento,
        nombre_archivo, ruta_archivo, observacion
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, data)
    conn.commit()
    conn.close()

def cargar_rutas():
    init_db()
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM evaluaciones_ruta ORDER BY id DESC", conn)
    conn.close()
    return df

def cargar_igafom():
    init_db()
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM parametros_igafom ORDER BY id DESC", conn)
    conn.close()
    return df

def cargar_evidencias():
    init_db()
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM evidencias ORDER BY id DESC", conn)
    conn.close()
    return df
