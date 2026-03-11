import pickle
from sklearn.cluster import KMeans
from data_preprocessing import load_data, preprocess_data

data_path = "../data/Mall_Customers.csv"

df = load_data(data_path)

X = preprocess_data(df)

model = KMeans(n_clusters=5, random_state=42)

model.fit(X)

with open("../models/kmeans_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained successfully")