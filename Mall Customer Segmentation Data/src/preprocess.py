from sklearn.preprocessing import LabelEncoder, StandardScaler

def preprocess_data(df):
    df = df.copy()
    
    # Convert 'Gender' to numeric
    le = LabelEncoder()
    df['Gender'] = le.fit_transform(df['Gender'])  # Male=1, Female=0
    
    # Select features for clustering
    features = df[['Gender', 'Age', 'Annual Income (k$)', 'Spending Score (1-100)']]
    
    # Scale features
    scaler = StandardScaler()
    scaled_features = scaler.fit_transform(features)
    
    return scaled_features
