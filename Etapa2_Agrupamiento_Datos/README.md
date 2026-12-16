# Etapa 2: Agrupamiento de datos

Códigos correspondientes a la **Etapa 2** del manual *Aprendizaje No Supervisado* (UANL, EIAO, enero 2026), comprendida entre las **páginas 33 y 53** (los bloques de código se encuentran en las **páginas 39 a 48**).

## ¿De qué trata esta etapa?

Esta etapa introduce las técnicas de **agrupamiento (clustering)** para organizar datos sin etiquetas previas en grupos con características similares. Se aborda el funcionamiento paso a paso de **K-Means** (desde la preparación y el escalamiento de los datos hasta el cálculo de centroides), cómo evaluar la calidad y el número óptimo de grupos mediante métricas como la **inercia (Método del Codo)** y el **coeficiente de silueta**, y otros enfoques de agrupamiento como el **traslape/probabilístico (GMM)** y el **clustering jerárquico** mediante dendrogramas.

## ¿Qué hace cada código?

> **Importante:** Ejecuta los scripts **en orden numérico**, ya que varios reutilizan variables definidas en los archivos anteriores (por ejemplo `X`, `X_scaled` y `scaler` de `2.1_datos_blobs_escalado.py`).

| Archivo | Qué hace | Páginas |
|---|---|---|
| `2.1_datos_blobs_escalado.py` | Genera un conjunto de datos sintéticos en 4 grupos (`make_blobs`), los estandariza con `StandardScaler` para equilibrar sus escalas y grafica los puntos originales. | 39 |
| `2.2_kmeans_fit_predict.py` | Aplica el algoritmo `KMeans` con 4 clusters sobre los datos escalados, asigna una etiqueta de grupo a cada punto y grafica los grupos junto con sus centroides reescalados. | 40–41 |
| `2.3_metodo_del_codo.py` | Ejecuta `KMeans` variando `k` de 2 a 9, guarda la inercia (WCSS) de cada modelo y grafica la curva del codo para identificar visualmente el número óptimo de clusters. | 41–42 |
| `2.4_metodo_de_silueta.py` | Calcula el `silhouette_score` promedio y el valor de silueta por muestra (`silhouette_samples`) para `k = 4`, dibujando el gráfico de silueta que muestra qué tan compactos y separados están los grupos. | 42–43 |
| `2.5_gmm_traslape.py` | Modela 3 grupos con traslape usando un Modelo de Mezclas Gaussianas (`GaussianMixture`), calcula las probabilidades de pertenencia de cada punto (`predict_proba`) y grafica tanto la asignación máxima como el grado de pertenencia al Cluster 0. | 45–47 |
| `2.6_clustering_jerarquico.py` | Genera 25 muestras escaladas, construye la matriz de enlaces jerárquicos con el método `ward` (`scipy.cluster.hierarchy.linkage`) y grafica el dendrograma para visualizar cómo se fusionan los grupos. | 48 |

## Dependencias

```bash
pip install numpy matplotlib scipy scikit-learn
```
