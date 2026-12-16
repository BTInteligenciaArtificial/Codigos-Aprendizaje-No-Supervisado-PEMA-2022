# Códigos de Aprendizaje No Supervisado (PEMA 2022)

Repositorio de códigos de ejemplo del manual **Aprendizaje No Supervisado** (1.ª edición, enero 2026), correspondiente a la Unidad de Aprendizaje de **4.º Semestre** del Bachillerato Técnico en Inteligencia Artificial de la **Universidad Autónoma de Nuevo León (UANL)** — **Escuela Industrial y Preparatoria Técnica “Álvaro Obregón” (EIAO)**.

## Propósito del manual

Desarrollar soluciones a problemas reales utilizando algoritmos de aprendizaje automático con datos no etiquetados, con el objetivo de identificar patrones para agrupar datos, aplicar técnicas de reducción de la dimensionalidad y evaluar modelos mediante métricas y visualizaciones objetivas.

## Estructura del repositorio

El repositorio está organizado por las etapas prácticas del manual que incluyen código en Python. Cada carpeta cuenta con su propio `README.md` con la descripción de los temas, librerías utilizadas y el rango exacto de páginas del manual.

| Etapa | Carpeta | Contenido principal | Páginas del manual |
|---|---|---|---|
| **Etapa 2** | [`Etapa2_Agrupamiento_Datos/`](Etapa2_Agrupamiento_Datos/README.md) | K-Means, método del codo (inercia), método de la silueta, GMM (traslape) y clustering jerárquico (dendrograma) | 33–53 (códigos: 39–48) |
| **Etapa 3** | [`Etapa3_Reduccion_Dimensionalidad/`](Etapa3_Reduccion_Dimensionalidad/README.md) | Selección de características sobre *Breast Cancer*: métodos de filtro (varianza, correlación, ANOVA, información mutua, ReliefF), envoltura (RFE) e híbrido | 54–72 (códigos: 59–69) |
| **Etapa 4** | [`Etapa4_Proyectos_Aprendizaje_No_Supervisado/`](Etapa4_Proyectos_Aprendizaje_No_Supervisado/README.md) | Reporte de resultados, matriz de confusión y ejemplo de regresión lineal con datos escalados | 73–88 (códigos: 82–84) |

> **Nota:** La **Etapa 1** (*Introducción a las técnicas de agrupamiento de datos*, págs. 9–32) es principalmente teórica y de exploración inicial con `kagglehub` y `pandas` (págs. 19–21).

## Requisitos y ejecución

### Dependencias

```bash
pip install numpy pandas matplotlib scipy scikit-learn skrebate
```

- `numpy`, `pandas`, `matplotlib`, `scipy`, `scikit-learn`: utilizados en todas las etapas.
- `skrebate`: requerido únicamente para `3.7_filtro_relief.py` en la Etapa 3.

### Cómo ejecutar los códigos

Ejecuta los archivos de cada carpeta **en orden numérico**, ya que varios bloques de código del manual son secuenciales y dependen de variables definidas en archivos anteriores (por ejemplo, `X`, `X_scaled`, `X_train` o `y_train`).

## Créditos del manual

- **Elaboración y captura:** DI. Rafael Alfredo Cavazos Martínez
- **Revisión técnica:** Ing. Roberto Uriel Ramos Betancourt (Coordinador de BT. en Inteligencia Artificial)
- **Revisión general:** DI. Rafael Alfredo Cavazos Martínez (Jefe de Formación para el Trabajo)
- **Autorización:** MRI. Laura Itzel Ramírez Ortega (Secretaria Académica)

## Fuentes de apoyo y consulta (pág. 89)

- **Básica:**
  - Müller, A. C., & Guido, S. (2016). *Introduction to machine learning with Python: A Guide for Data Scientists*. O’Reilly Media, Inc.
  - Bolón-Canedo, V., Sánchez-Maroño, N., & Alonso-Betanzos, A. (2015). *Feature selection for High-Dimensional Data*. Springer.
  - Marsland, S. (2014). *Machine learning: An Algorithmic Perspective* (2.ª ed.). CRC Press.
- **Complementaria:**
  - [UCI Machine Learning Repository](https://archive.ics.uci.edu)
  - [Kaggle](https://www.kaggle.com/)
  - [Scikit-Learn Documentation](https://scikit-learn.org/stable/)
