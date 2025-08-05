from load_data import load_data
from preprocess import preprocess_data
from clustering import find_best_k, run_kmeans
from visualize import plot_elbow, plot_clusters

def main():
    df = load_data("data/Mall_Customers.csv")
    
    print("First 5 rows:\n", df.head())
    
    data = preprocess_data(df)
    
    print("\nFinding best k using elbow method...")
    wcss = find_best_k(data)
    plot_elbow(wcss)
    
    # Try K=5 after elbow (or choose manually)
    print("\nRunning KMeans with k=5...")
    model, labels = run_kmeans(data, 5)
    
    print("\nVisualizing Clusters...")
    plot_clusters(data, labels)

if __name__ == "__main__":
    main()
