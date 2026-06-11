import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score


print("Debug")

train = pd.read_csv(r"C:\Users\matia\Downloads\AE\Financiamientos_2026_test.csv")

print("Debug")

kas = range(2, 8)
silhouettes = []

print("Debug")

for k in kas:
    kmeans = KMeans(n_clusters=k,random_state=1,n_init=25
    )

    labels = kmeans.fit_predict(train)
    pcs = silhouette_score(train, labels)
    silhouettes.append(pcs)

print("Debug")

plt.figure(figsize=(8, 5))
plt.plot(kas, silhouettes, marker="o")
plt.title("K Óptimo:")
plt.xlabel("Número de clusters")
plt.ylabel("Porcentaje")
plt.xticks(kas)
plt.grid(True)
plt.show()

