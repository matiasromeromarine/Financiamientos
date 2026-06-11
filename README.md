# Patrones en el financiamiento de viviendas en 2026

Proyecto final para la materia Modelación del Aprendizaje con Inteligencia Artificial — Tecnológico de Monterrey, Campus Querétaro.

**Integrantes:**
- Matías Romero Mariné
- Alejandro Rasgado Raymundo
- Amaury Manuel Santana Barrios


## Descripción

En este proyecto se utiliza el algoritmo de aprendizaje no supervisado K-Means para analizar un dataset sobre financiamientos de vivienda en México (SEDATU, 2026). El objetivo es identificar perfiles de solicitantes que tenga características similares.
Para elegir la cantidad adecuada de grupos se usa el análisis de silueta, posteriormente se aplica PCA para visualizar los resultados de forma visual en dos dimensiones.


## Requisitos

- Python 3.8 o superior
- pip

### Instalación de dependencias

Instala las librerías necesarias con:

```bash
pip install -r requirements.txt
```

## Librerías utilizadas

- pandas
- scikit-learn
- matplotlib



## Datos

El dataset proviene del **Sistema Nacional de Información e Indicadores de Vivienda (SNIIV)** de la Secretaría de Desarrollo Agrario, Territorial y Urbano (SEDATU):

> SEDATU. (2026). *Datos abiertos — Financiamientos 2026*. https://sniiv.sedatu.gob.mx/Reporte/Datos_abiertos

Coloca los archivos CSV dentro de la carpeta "data" antes de ejecutar los códigos:

```
data/Financiamientos_2026_train.csv
data/Financiamientos_2026_test.csv
```
## Cómo ejecutar el proyecto

### 1. Encontrar el número de clusters

Primero ejecuta:

```bash
python Silueta.py
```

Este programa calcula la puntuación de silueta para diferentes valores de k de 2 a 7 e imprime una gráfica para ayudar a visualizar el número de clusters más adecuado.

En nuestro caso, el mejor valor según la métrica fue k = 2, pero se decidió trabajar con **k = 5** para obtener una clasificación más detallada de los solicitantes.

### 2. Ejecutar el modelo K-Means

Después ejecuta:

```bash
python kmeans.py
```

Este código:

* Entrena el modelo K-Means con 5 clusters.
* Clasifica los datos de prueba.
* Genera gráficas utilizando PCA para visualizar los resultados.
* Muestra un resumen de las características promedio de cada cluster.

## Configuración utilizada

Para el K-Means:

* Número de clusters: 5
* random_state: 1
* n_init: 5
* PCA con 2 componentes

Para el análisis silueta:

* Valores de k evaluados: del 2 al 7
* random_state: 1
* n_init: 25


## Uso de Inteligencia Artificial

Se utilizó ChatGPT como herramienta de apoyo para la organización del proyecto y para apoyar en una parte del código relacionado con el resumen por cluster. Todo el contenido generado fue revisado y adaptado por el equipo.
