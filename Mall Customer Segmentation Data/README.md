# Customer Clustering with K-Means

This project clusters mall customers using the K-Means algorithm.

## Dataset
`Mall_Customers.csv` — contains info like Gender, Age, Income, Spending Score.

## Features used for Clustering
- Gender
- Age
- Annual Income (k$)
- Spending Score (1–100)

## Steps
1. Load and explore data
2. Preprocess (encode + scale)
3. Elbow Method to choose best k
4. Apply K-Means
5. Visualize clusters

## Requirements
- pandas
- matplotlib
- seaborn
- scikit-learn

## Run the project
```bash
python src/main.py
