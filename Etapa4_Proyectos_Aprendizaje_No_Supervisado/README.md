# Etapa 4: Proyectos de aprendizaje no supervisado

Códigos correspondientes a la **Etapa 4** del manual *Aprendizaje No Supervisado* (UANL, EIAO, enero 2026), comprendida entre las **páginas 73 y 88** (los bloques de código se encuentran en las **páginas 82 y 84**).

## ¿De qué trata esta etapa?

Esta etapa integra lo aprendido en el curso para aplicarlo a **proyectos con conjuntos de datos reales**. Cubre dónde obtener datos públicos (como *Kaggle*, *UCI Machine Learning Repository* y *Google Dataset Search*) y cómo diseñar, limpiar y documentar conjuntos propios; cómo aplicar reducción de dimensionalidad y agrupamiento en entornos reales o productivos; y cómo **reportar resultados de manera objetiva** usando múltiples métricas, tablas comparativas y visualizaciones gráficas.

## ¿Qué hace cada código?

> **Nota:** En el manual, el segundo bloque de código aparece en la página 84 bajo el apartado *"Ejemplos:"* al final de la explicación de la curva ROC (pág. 83), mostrando la preparación de datos escalados y el ajuste de un modelo de regresión lineal.

| Archivo | Qué hace | Páginas |
|---|---|---|
| `4.1_matriz_de_confusion.py` | Calcula la matriz de confusión a partir de etiquetas reales (`y_true`) y predichas (`y_pred`) de 3 clases y la grafica con `ConfusionMatrixDisplay` para visualizar aciertos y errores por clase. | 82 |
| `4.2_regresion_lineal_escalada.py` | Carga el dataset `load_breast_cancer`, lo divide en entrenamiento y prueba (`70/30`), estandariza las variables con `StandardScaler` y entrena un modelo `LinearRegression`. | 84 |

## Dependencias

```bash
pip install matplotlib scikit-learn
```
