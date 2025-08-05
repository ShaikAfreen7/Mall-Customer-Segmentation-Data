import matplotlib.pyplot as plt
import seaborn as sns

def plot_elbow(wcss):
    plt.figure(figsize=(8, 5))
    plt.plot(range(2, 11), wcss, marker='o')
    plt.title("Elbow Method")
    plt.xlabel("Number of Clusters (k)")
    plt.ylabel("WCSS")
    plt.grid(True)
    plt.show()

def plot_clusters(data, labels):
    plt.figure(figsize=(8, 6))
    sns.scatterplot(x=data[:, 2], y=data[:, 3], hue=labels, palette='Set2')
    plt.xlabel("Annual Income (k$)")
    plt.ylabel("Spending Score (1-100)")
    plt.title("Customer Segments")
    plt.legend()
    plt.show()
