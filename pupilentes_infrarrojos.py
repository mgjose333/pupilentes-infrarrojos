"""
================================================================================
SISTEMA DE ANÁLISIS CON PUPILENTES DE VISIÓN INFRARROJA
================================================================================

Programa: pupilentes_infrarrojos.py
Descripción: Sistema que utiliza pupilentes de visión nocturna/infrarroja
             para detectar información oculta en archivos de texto.
             Permite "ver" diferentes espectros de datos.

Autor: Macías Gutiérrez José Miguel
Universidad: Universidad Autónoma de Chiapas (UNACH)
Carrera: Licenciatura en Ingeniería en Desarrollo y Tecnologías de Software
Materia: Programación Estructurada
Profesor: Dr. Ricardo Vega Morales
Semestre: 1er Semestre
Fecha: 31 de Octubre de 2025

Contacto: jose.macias14@unach.mx
GitHub: github.com/mgjose333

================================================================================
SIN USAR FUNCIONES - Solo estructuras repetitivas (for, while, if)
================================================================================
"""

import re

# ============================================================
# INICIO DEL PROGRAMA
# ============================================================

print("="*60)
print("🔬 SISTEMA DE ANÁLISIS CON PUPILENTES INFRARROJOS")
print("   Tecnología de Visión Nocturna Avanzada")
print("="*60)

# Variables globales del sistema
archivo_a_analizar = 'misterioso.txt'
datos_archivo = []
total_lineas = 0
lineas_con_nombre = 0

# ============================================================
# CARGAR ARCHIVO
# ============================================================

print("\n📂 Intentando cargar archivo:", archivo_a_analizar)

try:
    archivo = open(archivo_a_analizar, 'r', encoding='utf-8')
    datos_archivo = archivo.readlines()
    archivo.close()
    print("✅ Archivo cargado exitosamente")
except:
    print("❌ Error: No se pudo abrir el archivo")
    exit()

# ============================================================
# ANÁLISIS ESTRUCTURAL DEL ARCHIVO
# ============================================================

total_lineas = len(datos_archivo)
lineas_con_nombre = 0

# Contar líneas que empiezan con "Nombre"
for linea in datos_archivo:
    linea_limpia = linea.strip()
    if len(linea_limpia) > 0:
        if linea_limpia.startswith("Nombre"):
            lineas_con_nombre += 1

print(f"\n{'='*60}")
print(f"📊 ANÁLISIS ESTRUCTURAL DEL ARCHIVO")
print(f"{'='*60}")
print(f"📝 Total de líneas en el archivo: {total_lineas}")
print(f"👥 Líneas que empiezan con 'Nombre': {lineas_con_nombre}")
print(f"💡 Se encontraron {lineas_con_nombre} registros de personas")
print(f"{'='*60}")

# ============================================================
# PUPILENTE 1: ESPECTRO TÉRMICO
# Detecta palabras clave importantes
# ============================================================

print(f"\n{'#'*60}")
print(f"🚀 INICIANDO ESCANEO MULTI-ESPECTRAL DE VISIÓN NOCTURNA")
print(f"{'#'*60}")

print("\n🔴 PupilTech Thermal-X1000 ACTIVADO - Modo visión nocturna")
print("🌡️ Escaneando firma térmica...")

# Palabras que emiten "calor" (son importantes)
palabras_calientes = ["Aprendizaje", "Mensaje", "Clave", "secreto", "Pista"]

# Almacenar resultados del pupilente térmico
resultados_termicos = []

# Escanear cada línea buscando palabras calientes
numero_linea = 0
for linea in datos_archivo:
    numero_linea += 1
    
    # Buscar si la línea contiene alguna palabra caliente
    for palabra in palabras_calientes:
        if palabra in linea:
            # Determinar intensidad térmica
            if "secreto" in linea.lower():
                intensidad = "🔥🔥🔥"
            else:
                intensidad = "🔥🔥"
            
            resultados_termicos.append((numero_linea, linea.strip(), intensidad))
            break  # Ya encontramos una palabra, no buscar más en esta línea

# Mostrar resultados del espectro térmico
print(f"\n{'='*60}")
print(f"📊 REPORTE DE ESPECTRO TÉRMICO - {len(resultados_termicos)} señales")
print(f"{'='*60}")

if len(resultados_termicos) > 0:
    for resultado in resultados_termicos:
        num_lin, contenido, intensidad = resultado
        print(f"Línea {num_lin} {intensidad}: {contenido}")
else:
    print("❄️ No se detectaron firmas térmicas")

print("⚫ PupilTech Thermal-X1000 desactivado\n")

# ============================================================
# PUPILENTE 2: ESPECTRO BINARIO
# Detecta y decodifica códigos binarios
# ============================================================

print("🔴 PupilTech Binary-Vision-Pro ACTIVADO - Modo visión nocturna")
print("🔢 Escaneando señales binarias en la oscuridad...")

# Almacenar resultados del pupilente binario
resultados_binarios = []

# Escanear cada línea buscando códigos binarios
numero_linea = 0
for linea in datos_archivo:
    numero_linea += 1
    
    # Verificar si la línea contiene 0s y 1s
    if '0' in linea and '1' in linea:
        # Extraer solo los dígitos binarios
        codigo_binario = ""
        for caracter in linea:
            if caracter in '01':
                codigo_binario += caracter
        
        # Si tenemos al menos 8 bits (1 byte), intentar decodificar
        if len(codigo_binario) >= 8:
            # Dividir en bytes de 8 bits
            texto_decodificado = ""
            i = 0
            
            while i < len(codigo_binario):
                # Tomar 8 bits
                if i + 8 <= len(codigo_binario):
                    byte = codigo_binario[i:i+8]
                    
                    # Convertir binario a decimal
                    try:
                        valor_decimal = int(byte, 2)
                        # Convertir decimal a carácter ASCII
                        caracter_ascii = chr(valor_decimal)
                        texto_decodificado += caracter_ascii
                    except:
                        pass
                
                i += 8
            
            if len(texto_decodificado) > 0:
                resultados_binarios.append((numero_linea, codigo_binario, texto_decodificado))

# Mostrar resultados del espectro binario
print(f"\n{'='*60}")
print(f"📡 DECODIFICACIÓN BINARIA - {len(resultados_binarios)} señales")
print(f"{'='*60}")

if len(resultados_binarios) > 0:
    for resultado in resultados_binarios:
        num_lin, binario, texto = resultado
        print(f"\nLínea {num_lin}:")
        
        # Mostrar solo los primeros 50 caracteres del binario
        if len(binario) > 50:
            print(f"  Binario: {binario[:50]}...")
        else:
            print(f"  Binario: {binario}")
        
        print(f"  Mensaje: {texto}")
else:
    print("🚫 No se detectaron señales binarias")

print("⚫ PupilTech Binary-Vision-Pro desactivado\n")

# ============================================================
# PUPILENTE 3: ESPECTRO NUMÉRICO
# Detecta coordenadas, códigos y números
# ============================================================

print("🔴 PupilTech Numeric-Infrared-360 ACTIVADO - Modo visión nocturna")
print("🎯 Escaneando coordenadas y señales numéricas...")

# Almacenar resultados del pupilente numérico
resultados_numericos = []

# Escanear cada línea buscando patrones numéricos
numero_linea = 0
for linea in datos_archivo:
    numero_linea += 1
    
    # Buscar coordenadas (formato: número, número)
    coordenadas = re.findall(r'(-?\d+\.?\d*),\s*(-?\d+\.?\d*)', linea)
    
    # Buscar números en general
    numeros = re.findall(r'\b\d+\b', linea)
    
    # Buscar códigos alfanuméricos (formato: XX-####)
    codigos = re.findall(r'\b[A-Z]{2}-\d+\b', linea)
    
    # Verificar si esta línea tiene algo interesante
    es_interesante = False
    
    if len(coordenadas) > 0:
        es_interesante = True
    
    if len(codigos) > 0:
        es_interesante = True
    
    if len(numeros) > 0:
        # Solo considerar si tiene palabras clave
        palabras_numericas = ["Edad", "Número", "Clave"]
        for palabra in palabras_numericas:
            if palabra in linea:
                es_interesante = True
                break
    
    if es_interesante:
        resultado = {
            'linea': numero_linea,
            'contenido': linea.strip(),
            'coordenadas': coordenadas,
            'codigos': codigos,
            'numeros': numeros
        }
        resultados_numericos.append(resultado)

# Mostrar resultados del espectro numérico
print(f"\n{'='*60}")
print(f"🔢 ANÁLISIS ESPECTRO NUMÉRICO - {len(resultados_numericos)} señales")
print(f"{'='*60}")

if len(resultados_numericos) > 0:
    for dato in resultados_numericos:
        print(f"\n📍 Línea {dato['linea']}: {dato['contenido']}")
        
        if len(dato['coordenadas']) > 0:
            print(f"   🌍 Coordenadas GPS: {dato['coordenadas']}")
        
        if len(dato['codigos']) > 0:
            print(f"   🔐 Códigos detectados: {dato['codigos']}")
        
        if len(dato['numeros']) > 0:
            print(f"   🔢 Valores numéricos: {dato['numeros']}")
else:
    print("📵 No se detectaron señales numéricas")

print("⚫ PupilTech Numeric-Infrared-360 desactivado\n")

# ============================================================
# REPORTE FINAL
# ============================================================

print(f"\n{'='*60}")
print(f"📋 REPORTE FINAL DE ANÁLISIS INFRARROJO")
print(f"{'='*60}")
print(f"Archivo analizado: {archivo_a_analizar}")
print(f"Pupilentes utilizados: 3")

# Calcular total de hallazgos
total_hallazgos = len(resultados_termicos) + len(resultados_binarios) + len(resultados_numericos)
print(f"Total de hallazgos: {total_hallazgos}")

if total_hallazgos > 0:
    print("\n✨ Análisis completado exitosamente")
    print("💡 Los pupilentes infrarrojos revelaron información oculta en la oscuridad")
else:
    print("\n❌ No se encontraron datos significativos")

print("\n" + "="*60)
print("🏁 Análisis finalizado")
print("="*60)

# ============================================================
# FIN DEL PROGRAMA
# ============================================================
