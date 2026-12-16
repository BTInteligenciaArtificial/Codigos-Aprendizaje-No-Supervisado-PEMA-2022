# Etapa 4: Proyectos de aprendizaje no supervisado

Códigos correspondientes a la **Etapa 4** del manual *Aprendizaje No Supervisado* (UANL, EIAO, enero 2026), comprendida entre las **páginas 73 y 88** (los bloques de código se encuentran en las **páginas 82 y 84**).

## Temas cubiertos en el manual

- **4.1 Conjuntos de datos en entornos reales** (págs. 74–78): uso de repositorios públicos (*Kaggle*, *UCI Machine Learning Repository*, *Google Dataset Search*) y buenas prácticas para crear datasets propios (diseño responsable, limpieza, *Dataset Nutrition Label*, estructura y trazabilidad).
- **4.2 Aplicación de técnicas de aprendizaje no supervisado** (págs. 78–79): aplicación de reducción de la dimensionalidad y agrupamiento de datos en entornos reales y productivos.
- **4.3 Reporte de resultados** (págs. 79–84): redacción objetiva, evaluación multi-métrica (clasificación, regresión y clustering), tablas comparativas y visualización mediante gráficos (matriz de confusión y curva ROC/AUC).

## Índice de códigos

> **Nota:** En el manual, el segundo bloque de código aparece en la página 84 bajo el apartado *"Ejemplos:"* al final de la explicación de la curva ROC (pág. 83), mostrando la carga, partición, escalamiento y ajuste de `LinearRegression` sobre `load_breast_cancer`.

| Archivo | Tema / Descripción | Sección del manual | Páginas |
|---|---|---|---|
| `01_matriz_de_confusion.py` | Cálculo y visualización gráfica de la matriz de confusión con `confusion_matrix` y `ConfusionMatrixDisplay` | 4.3 Reporte de Resultados — Gráficos | 82 |
| `02_regresion_lineal_escalada.py` | Carga de `load_breast_cancer`, división entrenamiento/prueba (`70/30`), escalamiento con `StandardScaler` y ajuste con `LinearRegression` | 4.3 Reporte de Resultados — Gráficos (Ejemplos) | 84 |

## Dependencias

```bash
pip install matplotlib scikit-learn
```
