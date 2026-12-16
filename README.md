# Códigos de Aprendizaje No Supervisado

Códigos de los ejemplos del Manual de Aprendizaje No Supervisado (UANL, EIAO, enero 2026), organizados por etapa. Cada archivo contiene solo el código de una parte del manual, en el mismo orden en que aparece.

## Cómo ejecutarlos

- Ejecuta los archivos de cada carpeta **en orden numérico**: varios usan variables definidas en archivos anteriores (por ejemplo, `X`, `X_train` o `X_scaled`).
- Dependencias: `numpy`, `pandas`, `matplotlib`, `scipy`, `scikit-learn` y `skrebate` (solo para ReliefF en la Etapa 3).

```bash
pip install numpy pandas matplotlib scipy scikit-learn skrebate
```

## Índice por etapa

Cada carpeta incluye su propio `README.md` con el detalle y rango de páginas de cada código. Los rangos de páginas corresponden a la numeración del manual.

- **[Etapa 2. Agrupamiento de datos](Etapa2_Agrupamiento_Datos/README.md)** (`Etapa2_Agrupamiento_Datos/`): K-Means, método del codo, silueta, GMM y clustering jerárquico (páginas 39–48).
- **[Etapa 3. Reducción de la dimensionalidad](Etapa3_Reduccion_Dimensionalidad/README.md)** (`Etapa3_Reduccion_Dimensionalidad/`): métodos de filtro, envoltura (RFE) y método híbrido sobre Breast Cancer (páginas 59–69).
- **[Etapa 4. Proyectos de aprendizaje no supervisado](Etapa4_Proyectos_Aprendizaje_No_Supervisado/README.md)** (`Etapa4_Proyectos_Aprendizaje_No_Supervisado/`): matriz de confusión y regresión lineal con datos escalados (páginas 82–84).
