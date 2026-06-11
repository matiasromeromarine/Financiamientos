import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

print("Debug")

train = pd.read_csv(r"C:\Users\matia\Downloads\AE\Financiamientos_2026_train.csv")
test = pd.read_csv(r"C:\Users\matia\Downloads\AE\Financiamientos_2026_test.csv")

print("Debug")

kmeans = KMeans(
    n_clusters=5,
    random_state=1,
    n_init=5
)

print("Debug")

entrenamiento = kmeans.fit_predict(train)
prueba = kmeans.predict(test)
train["cluster"] = entrenamiento
test["cluster"] = prueba

print("Debug")

pca = PCA(n_components=2)
pcatrain = pca.fit_transform(train)
pcatest = pca.transform(test)

print("Debug")

plt.figure(figsize=(8, 5))
plt.scatter(pcatrain[:, 0],pcatrain[:, 1],c=entrenamiento,s=10)
plt.title("Clusters de entrenamiento")
plt.xlabel("PC 1")
plt.ylabel("PC 2")
plt.grid(True)
plt.show()

print("Debug")

plt.figure(figsize=(8, 5))
plt.scatter(pcatest[:, 0],pcatest[:, 1],c=prueba,s=10)
plt.title("Clusters de prueba")
plt.xlabel("PC 1")
plt.ylabel("PC 2")
plt.grid(True)
plt.show()

print("Debug")

## Se utilizó chatGPT para el siguiente código:

columnas_resumen = [
    "sexo",
    "edad_rango",
    "ingresos_rango",
    "vivienda_valor",
    "acciones",
    "monto"
]

resumen_train = train.groupby("cluster")[columnas_resumen].mean()

resumen_train["cantidad"] = train["cluster"].value_counts().sort_index()

columnas_entidad = [
    col for col in train.columns
    if col.startswith("entidad_")
]

entidades_dominantes = []

for cluster in resumen_train.index:
    datos_cluster = train[train["cluster"] == cluster]
    
    promedios_entidad = datos_cluster[columnas_entidad].mean()
    
    entidad_dominante = promedios_entidad.idxmax().replace("entidad_", "")
    porcentaje = promedios_entidad.max() * 100
    
    entidades_dominantes.append(f"{entidad_dominante} ({porcentaje:.2f}%)")

resumen_train["entidad_dominante"] = entidades_dominantes

print("\nResumen por cluster:")
print(resumen_train.to_string())

resumen_test = test.groupby("cluster")[columnas_resumen].mean()

resumen_test["cantidad"] = test["cluster"].value_counts().sort_index()

columnas_entidad = [
    col for col in test.columns
    if col.startswith("entidad_")
]

entidades_dominantes = []

for cluster in resumen_test.index:
    datos_cluster = test[test["cluster"] == cluster]
    
    promedios_entidad = datos_cluster[columnas_entidad].mean()
    
    entidad_dominante = promedios_entidad.idxmax().replace("entidad_", "")
    porcentaje = promedios_entidad.max() * 100
    
    entidades_dominantes.append(f"{entidad_dominante} ({porcentaje:.2f}%)")

resumen_test["entidad_dominante"] = entidades_dominantes

print("\nResumen por cluster:")
print(resumen_test.to_string())

