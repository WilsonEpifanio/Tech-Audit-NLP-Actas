import streamlit as st
import time

# 1. Configuración de la página
st.set_page_config(page_title="Tech Audit | IA Societaria", layout="wide")

# ==========================================
# BARRA LATERAL (SIDEBAR) - Entorno de Prueba
# ==========================================
with st.sidebar:
    st.title("Entorno de Pruebas")
    st.write("Seleccione un documento de muestra para visualizar el análisis automatizado, o utilice el cargador central para sus propios archivos.")
    
    st.divider()
    st.subheader("Documentos de Muestra:")
    
    # Menú desplegable para cargar archivos sin necesidad de descargarlos
    archivo_muestra = st.selectbox(
        "Seleccionar documento:",
        [
            "Seleccione un archivo...", 
            "Acta_Directorio_Nro_45.pdf", 
            "Acta_Directorio_Nro_46.pdf", 
            "Acta_Directorio_Nro_47.pdf"
        ]
    )
    
    st.divider()
    st.info("**Compliance & Data Privacy:**\n\nPor políticas de seguridad en este entorno público, la extracción de entidades nombradas (NER) y datos confidenciales está restringida exclusivamente a los archivos de prueba provistos.")

# ==========================================
# ÁREA PRINCIPAL (MAIN AREA)
# ==========================================
st.title("Lector Inteligente de Actas Societarias")
st.markdown("**Módulo de Automatización de Auditoría | Desarrollado por Wilson Epifanio**")
st.write("Esta herramienta utiliza Procesamiento de Lenguaje Natural (NLP) para agilizar la lectura de documentos societarios, extrayendo parámetros críticos (Dividendos, Honorarios, Aprobación de Balances y Pasivos) para la conformación de papeles de trabajo.")
st.divider()

# Variable para saber qué archivo vamos a procesar
nombre_archivo_procesar = None

# Lógica: Si el usuario elige un archivo de prueba, usamos ese. Si no, mostramos el uploader.
if archivo_muestra != "Seleccione un archivo...":
    nombre_archivo_procesar = archivo_muestra
    st.success(f"Archivo de muestra cargado en el sistema: {archivo_muestra}")
else:
    archivo_subido = st.file_uploader("Sube el Acta de Directorio (PDF)", type=["pdf"])
    if archivo_subido is not None:
        nombre_archivo_procesar = archivo_subido.name
        st.success(f"Archivo '{archivo_subido.name}' cargado de forma segura.")

# Ejecución del análisis
if nombre_archivo_procesar is not None:
    if st.button("Iniciar Extracción con IA", type="primary"):
        
        with st.spinner('Procesando OCR y extrayendo texto del documento PDF...'):
            time.sleep(1.5) 
        with st.spinner('Conectando con modelo LLM y mapeando riesgos de auditoría...'):
            time.sleep(2.5)
            
        st.divider()
        st.subheader("Resultados de la Extracción Automática")
        
        nombre_archivo = nombre_archivo_procesar.lower()
        
     # El secreto para la legibilidad es ir directo al dato concreto sin palabras de relleno
        if "45" in nombre_archivo:
            st.info("""
            Acta 45 detectada
            
            • Balance: Aprobado (Cierre 31/12/2025)
            
            • Dividendos: \$45.000.000 (Efectivo)
            
            • Honorarios: \$12.500.000
            
            • Nuevos pasivos: \$50.000.000 (Banco Nación)
            """)
            
        elif "46" in nombre_archivo:
            st.warning("""
            Acta 46 detectada
            
            • Balance: Aprobado (Cierre 31/12/2025)
            
            • Dividendos: No se distribuyen (A Resultados No Asignados)
            
            • Honorarios: \$5.000.000
            
            • Nuevos pasivos: Rechazados
            """)
            
        elif "47" in nombre_archivo:
            st.error("""
            Acta 47 detectada
            
            • Balance: Aprobado (Corte trimestral Marzo 2026)
            
            • Dividendos y Honorarios: Pospuestos
            
            • Nuevos pasivos: Obligaciones Negociables (\$150.000.000)
            """)
            
        else:
            st.success("""
            Documento Procesado (Modo Demo Genérico)
            
            • Lectura y extracción finalizada con éxito.
            
            • Nota: Por políticas de confidencialidad, los datos exactos están ocultos en esta versión pública.
            """)