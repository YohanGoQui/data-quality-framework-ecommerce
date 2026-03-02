# 📊 Framework de Calidad de Datos — E-commerce

Este proyecto implementa un Framework de Calidad de Datos personalizado utilizando Python y pandas para evaluar la confiabilidad de un dataset transaccional de e-commerce.

El objetivo es identificar, medir y cuantificar problemas de calidad de datos antes de su uso en análisis o reporting.

## 🎯 Objetivos

Evaluar la calidad del dataset mediante las siguientes dimensiones:

Unicidad (validación de claves primarias)

Validez (valores inválidos en precios, pagos, dimensiones)

Consistencia (relaciones lógicas entre columnas)

Completitud (detección de valores nulos)

Temporalidad (orden cronológico correcto de eventos)

## 📦 Dataset

El dataset contiene información combinada de:

orders

order_items

payments

customers

products

sellers

Total de registros analizados: 118,434 filas

Cada fila representa una transacción de producto dentro de una orden.

## 📈 Resultados del análisis

Data Quality Score: 94.4%

Problemas principales identificados:

4.22% de duplicados en la clave primaria (order_id, order_item_id)

1.35% de inconsistencias en fechas de aprobación

Inconsistencias menores en fechas de entrega

Casos aislados de pagos inválidos

Estos problemas pueden afectar la confiabilidad del análisis y deben ser controlados en pipelines de datos productivos.

## ⚙️ Tecnologías utilizadas

Python

pandas

Jupyter Notebook

Git / GitHub

## 🧠 Enfoque

Se implementaron reglas personalizadas de validación para simular un entorno real de Data Quality, incluyendo:

Identificación de duplicados de clave primaria

Validación de valores negativos o inválidos

Verificación de consistencia cronológica

Cálculo de métricas de calidad

Cálculo de Data Quality Score global

## 📁 Estructura del proyecto

```text
data-quality-framework-ecommerce/

│
├── data/
│   ├── raw/
│   │   └── olist e-commerce dataset files
│   │
│   └── dirty_orders_dataset.csv
│
├── python/
│   ├── data_quality_analysis.ipynb
│   └── merge_files.py
│
├── requirements.txt
└── README.md
```

