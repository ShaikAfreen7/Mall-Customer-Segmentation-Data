from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

def find_best_k(data):
    wcss = []
    for k in range(2, 11):
        kmeans = KMeans(n_clusters=k, random_state=42)
        kmeans.fit(data)
        wcss.append(kmeans.inertia_)
    return wcss

def run_kmeans(data, k):
    model = KMeans(n_clusters=k, random_state=42)
    labels = model.fit_predict(data)
    return model, labels
