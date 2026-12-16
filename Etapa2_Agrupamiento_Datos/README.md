# Etapa 2: Agrupamiento de datos

Códigos correspondientes a la **Etapa 2** del manual *Aprendizaje No Supervisado* (UANL, EIAO, enero 2026), comprendida entre las **páginas 33 y 53** (los bloques de código se encuentran en las **páginas 39 a 48**).

## Temas cubiertos en el manual

- **2.1 K-Means** (págs. 34–43): funcionamiento iterativo con centroides, preparación previa de datos (variables cuantitativas, valores faltantes, escalamiento y valores atípicos), implementación en Python y métricas de evaluación.
- **2.2 Tipos de agrupamiento de datos** (págs. 44–49): exclusivo (*K-Means*), de traslape y probabilístico (*Gaussian Mixture Models — GMM*) y jerárquico (aglomerativo/divisivo con dendrograma).
- **2.3 Variantes de K-Means** (págs. 49–50): *K-Means++*, *Mini-Batch K-Means*, *Kernel K-Means*, *Fuzzy C-Means*, *K-Medoids*, *Bisecting K-Means*, *Streaming K-Means*, *K-Modes* y *K-Prototypes*.

## Índice de códigos

> **Importante:** Ejecuta los scripts **en orden numérico**. Por ejemplo, `02_kmeans_fit_predict.py` y `03_metodo_del_codo.py` utilizan `X`, `X_scaled` y `scaler` generados en `01_datos_blobs_escalado.py`.

| Archivo | Tema / Descripción | Sección del manual | Páginas |
|---|---|---|---|
| `01_datos_blobs_escalado.py` | Generación de datos sintéticos (`make_blobs`), estandarización con `StandardScaler` y gráfica de dispersión inicial | 2.1 Implementación de K-Means | 39 |
| `02_kmeans_fit_predict.py` | Entrenamiento de `KMeans(n_clusters=4)`, obtención de etiquetas (`fit_predict`) y visualización con centroides reescalados | 2.1 Implementación de K-Means | 40–41 |
| `03_metodo_del_codo.py` | Cálculo de inercia (WCSS) para `k` de 2 a 9 y gráfica del Método del Codo para elegir el número óptimo de clusters | 2.1 Métricas y evaluación | 41–42 |
| `04_metodo_de_silueta.py` | Cálculo del `silhouette_score` promedio y gráfica del coeficiente de silueta por cluster (`silhouette_samples`) para evaluar cohesión y separación | 2.1 Métricas y evaluación | 42–43 |
| `05_gmm_traslape.py` | Clustering suave/probabilístico con `GaussianMixture` (`predict_proba`) sobre datos con traslape y visualización de probabilidades de pertenencia | 2.2 Tipos de agrupamiento: Traslape | 45–47 |
| `06_clustering_jerarquico.py` | Agrupamiento jerárquico aglomerativo con método `ward` (`scipy.cluster.hierarchy.linkage`) y generación del dendrograma | 2.2 Tipos de agrupamiento: Jerárquico | 48 |

## Dependencias

```bash
pip install numpy matplotlib scipy scikit-learn
```
