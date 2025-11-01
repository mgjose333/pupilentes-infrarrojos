# 🔬 Sistema de Análisis con Pupilentes Infrarrojos

**Python 3.7+ | Estado: Activo | Licencia: MIT**

## 📋 Descripción

Sistema avanzado de análisis de datos que utiliza **pupilentes de visión nocturna/infrarroja** para detectar información oculta en archivos de texto. Inspirado en la tecnología de visión nocturna real, este programa puede "ver" diferentes espectros de datos que normalmente permanecerían invisibles.

### 🎯 Concepto

Los pupilentes infrarrojos modernos permiten ver en la oscuridad detectando radiación infrarroja. Este programa aplica esa misma idea de forma metafórica: cada tipo de pupilente "ve" un tipo diferente de información:

- 🌡️ **Espectro Térmico**: Detecta palabras clave importantes (como sensores de calor)
- 🔢 **Espectro Binario**: Decodifica códigos binarios ocultos
- 🎯 **Espectro Numérico**: Identifica coordenadas, códigos y números secretos

## ✨ Características

- ✅ **Programación Orientada a Objetos**: Clases bien estructuradas con herencia
- ✅ **Análisis Multi-Espectral**: Tres tipos diferentes de pupilentes especializados
- ✅ **Detección Automática**: Encuentra información oculta sin intervención manual
- ✅ **Reportes Detallados**: Genera informes completos de todos los hallazgos
- ✅ **Análisis Estructural**: Cuenta líneas totales y registros de nombres
- ✅ **Decodificación Binaria**: Convierte códigos binarios a texto legible
- ✅ **Detección de Coordenadas GPS**: Identifica ubicaciones geográficas

## 🚀 Requisitos

- Python 3.7 o superior
- No requiere librerías externas (usa solo módulos estándar)

## 📦 Instalación

1. Clona o descarga los archivos del proyecto:
```bash
git clone https://github.com/mgjose333/pupilentes-infrarrojos.git
cd pupilentes-infrarrojos
```

2. Asegúrate de tener Python instalado:
```bash
python --version
```

3. Los archivos necesarios son:
   - `pupilentes_infrarrojos.py` - Programa principal
   - `misterioso.txt` - Archivo de datos de ejemplo

## 🎮 Uso

### Ejecución Básica

```bash
python pupilentes_infrarrojos.py
```

### Ejemplo de Salida

```
============================================================
🔬 SISTEMA DE ANÁLISIS CON PUPILENTES INFRARROJOS
   Tecnología de Visión Nocturna Avanzada
============================================================

🔧 Instalando pupilentes de visión nocturna...
✅ Pupilente PupilTech Thermal-X1000 instalado
✅ Pupilente PupilTech Binary-Vision-Pro instalado
✅ Pupilente PupilTech Numeric-Infrared-360 instalado

============================================================
📊 ANÁLISIS ESTRUCTURAL DEL ARCHIVO
============================================================
📝 Total de líneas en el archivo: 32
👥 Líneas que empiezan con 'Nombre': 4
💡 Se encontraron 4 registros de personas
============================================================
```

## 🏗️ Estructura del Proyecto

```
pupilentes-infrarrojos/
│
├── pupilentes_infrarrojos.py    # Programa principal
├── misterioso.txt                # Archivo de datos de ejemplo
└── README.md                     # Este archivo
```

## 📚 Clases Principales

### 1. `PupilenteInfrarrojo` (Clase Base)
Clase abstracta que define el comportamiento básico de todos los pupilentes.

**Atributos:**
- `modelo`: Nombre del modelo de pupilente
- `rango_deteccion`: Tipo de espectro que detecta
- `activado`: Estado de activación
- `datos_capturados`: Información detectada

**Métodos:**
- `activar()`: Activa el modo de visión nocturna
- `desactivar()`: Desactiva el pupilente
- `escanear(datos)`: Método base para escanear datos

### 2. `PupilenteEspectroTermico`
Detecta "firmas térmicas" en los datos (palabras clave importantes).

**Palabras detectadas:**
- Aprendizaje
- Mensaje
- Clave
- Secreto
- Pista

**Intensidad térmica:**
- 🔥🔥🔥 - Alta intensidad (contiene "secreto")
- 🔥🔥 - Intensidad media (otras palabras clave)

### 3. `PupilenteEspectroBinario`
Encuentra y decodifica códigos binarios ocultos en el texto.

**Funcionalidad:**
- Detecta secuencias de 0s y 1s
- Convierte binario a ASCII
- Muestra el mensaje decodificado

### 4. `PupilenteEspectroNumerico`
Identifica patrones numéricos: coordenadas, códigos y números especiales.

**Detecta:**
- 🌍 Coordenadas GPS (formato: lat, lon)
- 🔐 Códigos alfanuméricos (formato: XX-####)
- 🔢 Números significativos

### 5. `SistemaVisionInfrarroja`
Coordinador central que gestiona todos los pupilentes y genera reportes.

**Métodos principales:**
- `instalar_pupilente(pupilente)`: Agrega un nuevo pupilente al sistema
- `cargar_archivo(ruta)`: Carga el archivo a analizar
- `analizar_estructura_archivo()`: Cuenta líneas y registros de nombres
- `escaneo_completo()`: Ejecuta todos los pupilentes
- `generar_reporte_final()`: Crea el reporte consolidado

## 🔍 Funcionalidades Detalladas

### Análisis de Estructura de Archivo

El sistema incluye una función especial que:

1. **Cuenta el total de líneas** del archivo
2. **Identifica cuántos nombres hay** (líneas que empiezan con "Nombre")
3. **Muestra estadísticas** antes del escaneo infrarrojo

```python
def analizar_estructura_archivo(self):
    """
    Analiza la estructura del archivo:
    - Cuenta el total de líneas
    - Cuenta cuántas líneas empiezan con "Nombre"
    """
    self.total_lineas = len(self.datos_leidos)
    self.lineas_con_nombre = 0
    
    for linea in self.datos_leidos:
        linea_limpia = linea.strip()
        if linea_limpia.startswith("Nombre"):
            self.lineas_con_nombre += 1
```

### Escaneo Multi-Espectral

El sistema realiza tres tipos de análisis en paralelo:

```
📊 ESPECTRO TÉRMICO → Palabras clave
📡 ESPECTRO BINARIO → Códigos binarios
🔢 ESPECTRO NUMÉRICO → Coordenadas y números
```

## 📊 Ejemplo de Análisis

### Archivo de Entrada (misterioso.txt)
```
Nombre: Alicia
Edad: 23
Ciudad: Tuxtla
Aprendizaje: Python básico

Código binario: 01001000 01101111 01101100 01100001
Coordenadas: 16.759, -93.113
Clave: ZX-1024
```

### Resultados del Análisis

**Análisis Estructural:**
- Total de líneas: 32
- Registros de personas: 4

**Espectro Térmico:**
- 10 señales térmicas detectadas
- Palabras clave: Aprendizaje, Mensaje, Clave, secreto

**Espectro Binario:**
- 1 código decodificado: "Hola"

**Espectro Numérico:**
- Coordenadas GPS: (16.759, -93.113)
- Código: ZX-1024
- Edades: 23, 27, 21, 24
- Número secreto: 42

## 🎨 Características Visuales

El programa utiliza emojis y formato de colores para mejor legibilidad:

- 🔴 Pupilente activado
- ⚫ Pupilente desactivado
- 🔥 Señal térmica
- 🌍 Coordenadas GPS
- 🔐 Código detectado
- 🔢 Valor numérico
- ✨ Análisis exitoso
- ❌ Error
- ⚠️ Advertencia

## 🧪 Casos de Uso

1. **Análisis de bases de datos**: Encuentra patrones ocultos en archivos de texto
2. **Extracción de información**: Identifica automáticamente datos importantes
3. **Decodificación**: Convierte códigos binarios a texto legible
4. **Geolocalización**: Detecta coordenadas GPS en documentos
5. **Auditoría de archivos**: Analiza estructura y contenido de archivos

## 🔧 Personalización

### Agregar Nuevas Palabras Térmicas

Modifica la lista en `PupilenteEspectroTermico.__init__()`:

```python
self.palabras_calientes = ["Aprendizaje", "Mensaje", "Clave", 
                           "secreto", "Pista", "TuPalabra"]
```

### Crear un Nuevo Tipo de Pupilente

```python
class PupilenteEspectroCustom(PupilenteInfrarrojo):
    def __init__(self):
        super().__init__("Mi-Pupilente-Custom", "Mi-Espectro")
    
    def escanear(self, lineas):
        datos = super().escanear(lineas)
        # Tu lógica aquí
        return resultados
```

## 🐛 Solución de Problemas

### Error: "Archivo no encontrado"
**Solución**: Verifica que `misterioso.txt` esté en el mismo directorio que el script.

### No se detectan códigos binarios
**Solución**: Asegúrate de que el código binario tenga al menos 8 dígitos (1 byte).

### Problemas de codificación
**Solución**: El programa usa UTF-8. Si tu archivo tiene otra codificación, conviértelo primero.

## 📈 Estadísticas del Proyecto

- **Líneas de código**: ~350
- **Clases**: 5
- **Métodos**: 15+
- **Tipos de análisis**: 3
- **Emojis utilizados**: 20+

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Si quieres mejorar este proyecto:

1. Fork el repositorio
2. Crea una rama para tu feature (`git checkout -b feature/NuevoEspectro`)
3. Commit tus cambios (`git commit -m 'Añadir nuevo espectro X'`)
4. Push a la rama (`git push origin feature/NuevoEspectro`)
5. Abre un Pull Request

## 📝 Changelog

### Versión 1.1 (Actual)
- ✅ Agregada función de análisis estructural
- ✅ Contador de líneas totales
- ✅ Contador de registros con "Nombre"
- ✅ Mejoras en reportes visuales

### Versión 1.0
- ✅ Implementación inicial
- ✅ Tres tipos de pupilentes
- ✅ Sistema de escaneo multi-espectral
- ✅ Generación de reportes

## 📜 Licencia

Proyecto educativo - Uso libre para fines académicos.  
Desarrollado como parte del curso de Programación Estructurada en la UNACH.

## 👨‍💻 Autor

**Nombre:** Macías Gutiérrez José Miguel  
**Universidad:** Universidad Autónoma de Chiapas (UNACH)  
**Carrera:** Licenciatura en Ingeniería en Desarrollo y Tecnologías de Software  
**Materia:** Programación Estructurada  
**Profesor:** Dr. Ricardo Vega Morales  
**Semestre:** 1er Semestre  
**Fecha:** Octubre 2025

Proyecto creado como ejercicio educativo de programación en Python.

**Tecnologías:**
- Python 3.x
- Estructuras repetitivas (for, while, if)
- Expresiones regulares
- Procesamiento de archivos

## 🌟 Agradecimientos

- Inspirado en la tecnología real de visión nocturna e infrarroja
- Basado en el ejercicio del archivo `misterioso.txt`
- Creado con fines educativos

## 📞 Contacto

¿Preguntas o sugerencias? 

- 📧 Email: jose.macias14@unach.mx
- 🐙 GitHub: [github.com/mgjose333](https://github.com/mgjose333)

---

⭐ Si este proyecto te fue útil, considera darle una estrella en GitHub

**Hecho con 💚 y ☕ en Tuxtla, Chiapas**

🔬 *"Ver lo invisible, descubrir lo oculto"* 🔬
