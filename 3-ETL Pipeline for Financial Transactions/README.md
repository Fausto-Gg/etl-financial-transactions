ETL Pipeline for Financial Transactions
Financial Data Engineering Project

Descripción_

Este proyecto implementa un pipeline ETL completo para procesar, limpiar, transformar y analizar transacciones financieras, simulando un flujo real utilizado en entornos bancarios o fintech.

El pipeline cubre desde la ingesta de datos crudos, pasando por transformaciones analíticas, hasta la generación de dashboards y reportes listos para negocio.


 ---Objetivos del proyecto---

-Construir un ETL robusto y modular

-Aplicar buenas prácticas de Data Engineering

-Generar métricas relevantes para banca y medios de pago

-Crear artefactos listos para stakeholders no técnicos


 ---Dataset---

Fuente: Dataset sintético de transacciones financieras

Registros: 5.000 transacciones

Campos clave:

-transaction_id

-client_id

-amount

-timestamp

-merchant

-category

-channel

-status

-card_type


 ---Pipeline ETL---
 ---1: Extract---

-Lectura de datos desde CSV

-Validación de esquema

-Control de valores nulos


 ---2: Transform---

-Conversión de timestamps

-Creación de variables temporales (año, mes, día)

-Normalización de montos

-Control de valores extremos

-Limpieza de datos inconsistentes


 ---1: Load---

-Persistencia en base de datos SQLite

-Separación entre datos crudos y datos transformados

-Consultas optimizadas con SQL


 ---Análisis y Métricas---

El proyecto incluye análisis como:

-Distribución de estados de transacciones

-Volumen por comercio

-Comportamiento por canal

-Evolución temporal de transacciones

-Volumen total por mes

-Métricas agregadas listas para reporting

-Los resultados se visualizan mediante gráficos y se exportan como imágenes y PDF.


 ---Dashboard y Reportes---

-Gráficos exportados en formato PNG

-Dashboard consolidado en PDF

-Listo para ser presentado a negocio o management


 ---Tecnologías utilizadas---

-Python

-Pandas

-SQLite

-SQL

-Matplotlib

-Jupyter Notebook

-FPDF


 ---Enfoque profesional---

-Este proyecto está diseñado siguiendo criterios reales de:

-Data Engineering

-Analítica financiera

-Preparación de datos para banca / fintech

-Escalabilidad y mantenibilidad


 ---Posibles mejoras---

-Orquestación con Airflow

-Persistencia en PostgreSQL

-Dashboards interactivos (Power BI / Tableau)

-Automatización del pipeline

 ---Autor---

Fausto Gallo
Proyecto de portfolio – Data Analyst / Data Engineer