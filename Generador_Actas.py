from fpdf import FPDF

def crear_acta(numero, texto):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.multi_cell(0, 10, txt=texto)
    nombre_archivo = f"Acta_Directorio_Nro_{numero}.pdf"
    pdf.output(nombre_archivo)
    print(f"✅ Generado: {nombre_archivo}")

# Acta 45: Escenario Normal (Aprobación y Dividendos)
texto_45 = """ACTA DE DIRECTORIO NRO. 45
En la Ciudad Autónoma de Buenos Aires, a los 15 días del mes de abril de 2026, se reúnen los miembros del Directorio de "Tech Solutions S.A.". 
1. Consideración de la Memoria y Estados Contables al 31 de diciembre de 2025. Se aprueban por unanimidad.
2. Tratamiento de Resultados. Se destina $ 15.000.000 a Reserva Legal y se distribuyen $ 45.000.000 como dividendos en efectivo.
3. Honorarios al Directorio. Se aprueban $ 12.500.000 por la labor del ejercicio 2025.
4. Financiamiento. Se aprueba tomar un crédito con Banco Nación por $ 50.000.000 para recambio tecnológico.
Sin más asuntos, se levanta la sesión."""

# Acta 46: Escenario Austero (Sin dividendos)
texto_46 = """ACTA DE DIRECTORIO NRO. 46
En la ciudad de Junín, a los 10 días de mayo de 2026, se reúne el Directorio de "Salud y Gestión S.A.".
1. Se aprueban los Estados Contables al 31/12/2025.
2. Debido al contexto macroeconómico, se resuelve por unanimidad NO distribuir dividendos y enviar la totalidad de las utilidades ($8.000.000) a Resultados No Asignados.
3. Se fijan los honorarios del directorio en $5.000.000.
4. No se autoriza la toma de nuevos pasivos financieros durante el corriente trimestre.
Sin más, se levanta la sesión."""

# Acta 47: Escenario de Riesgo (Alto endeudamiento)
texto_47 = """ACTA DE DIRECTORIO NRO. 47
En CABA, el 20 de junio de 2026, el Directorio de "Expansion Group S.A." resuelve:
1. Aprobar el balance de corte trimestral (marzo 2026).
2. Aprobar un endeudamiento extraordinario mediante la emisión de Obligaciones Negociables por $150.000.000 para financiar la apertura de nuevas sucursales.
3. El tratamiento de honorarios y dividendos se pospone para la asamblea anual.
Fin del acta."""

print("Generando actas de prueba...")
crear_acta("45", texto_45)
crear_acta("46", texto_46)
crear_acta("47", texto_47)
print("¡Archivos listos para auditar!")