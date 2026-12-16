# Etapa 3: Reducción de la dimensionalidad

Códigos correspondientes a la **Etapa 3** del manual *Aprendizaje No Supervisado* (UANL, EIAO, enero 2026), comprendida entre las **páginas 54 y 72** (los bloques de código se encuentran en las **páginas 59 a 69**).

## Temas cubiertos en el manual

- **3.1 Fundamentos de reducción de la dimensionalidad** (págs. 55–59): alta dimensionalidad, maldición de la dimensionalidad, ruido, redundancia de variables y antecedentes (PCA de Pearson/Hotelling y LDA de Fisher).
- **3.2 Selección de características (*Feature Selection*)** (págs. 59–65):
  - **Métodos de Filtro:** evaluación independiente del modelo mediante varianza, correlación, pruebas estadísticas univariadas (ANOVA), información mutua y *ReliefF*.
  - **Métodos de Envoltura (*Wrapper*):** evaluación de subconjuntos usando el desempeño de un modelo (*RFE*, *RFECV*, *SFS*, *SBS*, algoritmos genéticos y heurísticas).
  - **Métodos Integrados / Híbridos:** combinación de filtro y envoltura para equilibrar eficiencia computacional y precisión.
- **3.3 Aplicación de selección de características** (págs. 65–69): comparación práctica usando el conjunto **Breast Cancer Wisconsin** (`load_breast_cancer`, 569 muestras y 30 características numéricas continuas).

## Índice de códigos

> **Importante:** Ejecuta los scripts **en orden numérico**. Los archivos de filtro (`02`–`07`) usan `X` e `y` cargados en `01_cargar_breast_cancer.py`; `09` continúa las variables de `08`, y `11` imprime la comparación final de `10`.

| Archivo | Tema / Descripción | Sección del manual | Páginas |
|---|---|---|---|
| `01_cargar_breast_cancer.py` | Carga del dataset `load_breast_cancer` en un `DataFrame` de `pandas` (`(569, 30)`) | 3.2 Métodos de Filtro | 59 |
| `02_filtro_varianza.py` | Eliminación de características con baja varianza usando `VarianceThreshold(threshold=0.01)` | 3.2 Métodos de Filtro (1. Varianza) | 60 |
| `03_filtro_correlacion_entre_caracteristicas.py` | Detección y eliminación de características redundantes con correlación absoluta > 0.9 | 3.2 Métodos de Filtro (2. Correlación entre características) | 60 |
| `04_filtro_correlacion_con_objetivo.py` | Selección de las `top_k = 10` características con mayor correlación absoluta respecto a la variable objetivo | 3.2 Métodos de Filtro (3. Correlación con la variable objetivo) | 61 |
| `05_filtro_anova_selectkbest.py` | Selección univariada de las `k = 10` mejores características mediante prueba ANOVA (`SelectKBest` + `f_classif`) | 3.2 Métodos de Filtro (4. Pruebas estadísticas univariadas) | 61–62 |
| `06_filtro_informacion_mutua.py` | Selección de las `k = 10` características con mayor dependencia lineal y no lineal usando `mutual_info_classif` | 3.2 Métodos de Filtro (5. Información mutua) | 62 |
| `07_filtro_relief.py` | Evaluación de relevancia comparando instancias cercanas de distintas clases con `skrebate.ReliefF` (`k = 10`) | 3.2 Métodos de Filtro (6. Relief y ReliefF) | 63 |
| `08_envoltura_rfe.py` | Eliminación Recursiva de Características (`RFE`) con `DecisionTreeClassifier` para seleccionar 10 variables | 3.3 Aplicación (Método de envoltura) | 66 |
| `09_envoltura_rfe_comparacion.py` | Comparación de exactitud (*accuracy*) de `DecisionTreeClassifier` usando todas las características vs. RFE | 3.3 Aplicación (Método de envoltura) | 66–67 |
| `10_metodo_hibrido.py` | Flujo híbrido con `RandomForestClassifier`: original (30) → filtro ANOVA (10) → RFE (5) | 3.3 Aplicación (Método Híbrido) | 67–68 |
| `11_comparacion_resultados.py` | Impresión del resumen comparativo de *accuracy* (30 vs. 10 vs. 5 características) | 3.3 Aplicación (Comparación de resultados) | 68–69 |

## Dependencias

```bash
pip install numpy pandas scikit-learn skrebate
```
