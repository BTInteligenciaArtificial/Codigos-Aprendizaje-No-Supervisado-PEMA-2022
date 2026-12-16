# Etapa 3: Reducción de la dimensionalidad

Códigos correspondientes a la **Etapa 3** del manual *Aprendizaje No Supervisado* (UANL, EIAO, enero 2026), comprendida entre las **páginas 54 y 72** (los bloques de código se encuentran en las **páginas 59 a 69**).

## ¿De qué trata esta etapa?

Esta etapa explica por qué trabajar con demasiadas variables (*alta dimensionalidad* o *maldición de la dimensionalidad*) introduce ruido, redundancia y mayor riesgo de sobreajuste, y cómo resolverlo mediante **selección de características (*Feature Selection*)**. Todos los ejemplos prácticos trabajan con el conjunto **Breast Cancer Wisconsin** (569 muestras y 30 variables numéricas) aplicando tres enfoques: **métodos de filtro** (independientes del modelo), **métodos de envoltura** (guiados por el desempeño de un modelo) y un **método híbrido** que combina ambos.

## ¿Qué hace cada código?

> **Importante:** Ejecuta los scripts **en orden numérico**. Los filtros (`3.2`–`3.7`) usan `X` e `y` de `3.1_cargar_breast_cancer.py`; `3.9` continúa las variables de `3.8`, y `3.11` imprime la tabla final de `3.10`.

| Archivo | Qué hace | Páginas |
|---|---|---|
| `3.1_cargar_breast_cancer.py` | Carga el dataset `load_breast_cancer` de `scikit-learn` en un `DataFrame` de `pandas` (`X` de `569 x 30` y `y` como objetivo). | 59 |
| `3.2_filtro_varianza.py` | Elimina las características casi constantes cuya varianza es menor a `0.01` usando `VarianceThreshold`, reduciendo de 30 a 14 variables. | 60 |
| `3.3_filtro_correlacion_entre_caracteristicas.py` | Calcula la matriz de correlación entre pares de variables y elimina una de cada par con correlación absoluta mayor a `0.9` para quitar redundancia (deja 20 variables). | 60 |
| `3.4_filtro_correlacion_con_objetivo.py` | Mide la correlación de cada característica contra la variable objetivo `y` y conserva las 10 con mayor correlación absoluta. | 61 |
| `3.5_filtro_anova_selectkbest.py` | Aplica la prueba estadística ANOVA (`f_classif`) mediante `SelectKBest` para seleccionar las 10 características más significativas respecto a la clase. | 61–62 |
| `3.6_filtro_informacion_mutua.py` | Usa `SelectKBest` con `mutual_info_classif` para seleccionar las 10 variables con mayor dependencia (lineal y no lineal) frente al objetivo. | 62 |
| `3.7_filtro_relief.py` | Evalúa qué características distinguen mejor instancias cercanas de clases distintas mediante `ReliefF` (`skrebate`) y selecciona las 10 principales. | 63 |
| `3.8_envoltura_rfe.py` | Divide los datos en entrenamiento/prueba (`70/30`) y aplica Eliminación Recursiva de Características (`RFE`) con un árbol de decisión para elegir las 10 mejores variables. | 66 |
| `3.9_envoltura_rfe_comparacion.py` | Entrena dos `DecisionTreeClassifier` —uno con las 30 características originales y otro con las 10 seleccionadas por RFE— y compara su exactitud (*accuracy*). | 66–67 |
| `3.10_metodo_hibrido.py` | Implementa un flujo híbrido con `RandomForestClassifier`: evalúa el modelo original (30 variables), aplica filtro ANOVA (10 variables) y refina con RFE (5 variables), midiendo la *accuracy* en cada paso. | 67–68 |
| `3.11_comparacion_resultados.py` | Imprime el resumen comparativo de *accuracy* obtenido en `3.10_metodo_hibrido.py` (30 vs. 10 vs. 5 características). | 68–69 |

## Dependencias

```bash
pip install numpy pandas scikit-learn skrebate
```
