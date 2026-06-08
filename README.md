# Tech Audit: Lector Inteligente de Actas Societarias (NLP)

Este proyecto es una aplicación web interactiva desarrollada para optimizar el relevamiento de información societaria en procesos de auditoría externa. 

## Contexto y Desafío
La lectura exhaustiva de actas de directorio y asamblea representa un cuello de botella operativo en las etapas de planificación y ejecución de auditoría. La identificación de parámetros críticos (aprobación de estados financieros, distribución de utilidades, honorarios al directorio y nuevos pasivos) requiere una inversión de tiempo significativa que puede automatizarse.

## Arquitectura de la Solución
Se desarrolló una interfaz web mediante **Streamlit** que simula la integración de un motor de Procesamiento de Lenguaje Natural (NLP). El sistema permite cargar documentos legales en formato PDF y extrae de manera estructurada los hallazgos de auditoría, clasificándolos según su nivel de riesgo e impacto contable.

## Impacto y Resultados Clave
* **Reducción de Tiempos:** Transforma horas de lectura manual en segundos de procesamiento automatizado.
* **Estandarización de Papeles de Trabajo:** Devuelve resultados estructurados y listos para ser incorporados a la matriz de riesgos del equipo de auditoría.
* **UX y Seguridad:** Incorpora un entorno de pruebas (*Sandbox*) con documentos de muestra y protocolos simulados de enmascaramiento de datos (Data Privacy) para preservar el secreto profesional.

## Stack Tecnológico
* **Python 3**
* **Streamlit** (Desarrollo del Frontend Web interactivo)
