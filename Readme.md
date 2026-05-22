# Proyecto Limpieza y Transformación de Datos Veterinarios

Sistema desarrollado en Python utilizando `pandas` para limpiar, formatear y transformar un dataset veterinario.

---

# Objetivo

Procesar un archivo CSV con información de mascotas para:

- Detectar errores
- Limpiar datos inválidos
- Estandarizar formatos
- Transformar variables
- Generar trazabilidad mediante logs
- Exportar un dataset limpio listo para análisis

---

# Tecnologías Utilizadas

- Python 3
- pandas
- numpy
- logging
- Git

---

# Estructura del Proyecto

```txt
Actividad IA/
│
├── data/
│   ├── raw/
│   │   └── mascotas.csv
│   │
│   └── processed/
│       ├── temp1.csv
│       ├── temp2.csv
│       └── mascotas_clean.csv
│
├── limpieza/
│   └── limpiar_csv.py
│
├── formato/
│   └── formatear_csv.py
│
├── transformacion/
│   └── transformar_csv.py
│
├── logs/
│   ├── limpieza.log
│   ├── formato.log
│   └── transformacion.log
│
├── main.py
│
└── README.md
'''
---
# 1. Limpieza de Datos

Archivo: limpieza/limpiar_csv.py

Procesos realizados
Eliminación de filas vacías
Eliminación de duplicados
Conversión de columnas numéricas
Corrección de edades negativas
Corrección de pesos inválidos
Imputación de valores faltantes utilizando medianas por especie

---
# 2. Formateo de Datos

Archivo: formato/formatear_csv.py

Procesos realizados
Normalización de nombres
Corrección de mayúsculas y minúsculas
Estandarización de especies
Formato uniforme de fechas
Limpieza de espacios innecesarios
Ordenamiento por id_mascota

---
# 3. Transformación de Datos

Archivo: transformacion/transformar_csv.py

Procesos realizados
Creación de columna rango_peso
Conversión de fechas a datetime
Extracción de mes y año
Cálculo de años_cliente
Codificación de especies mediante pd.get_dummies()

---
Sistema de Logs

Cada módulo genera su propio archivo .log.

Archivos generados
logs/
├── limpieza.log
├── formato.log
└── transformacion.log

---
Flujo del Programa

Se carga el CSV original
Se ejecuta la limpieza
Se ejecuta el formateo
Se ejecuta la transformación
Se exporta el archivo final
Se generan logs automáticamente
