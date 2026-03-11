import pickle
import pandas as pd

model = pickle.load(open("models/kmeans_model.pkl","rb"))

def predict_cluster(gender, age, income, score):

    gender = 1 if gender == "Female" else 0

    data = pd.DataFrame(
        [[gender, age, income, score]],
        columns=["Gender","Age","Annual Income (k$)","Spending Score (1-100)"]
    )

    cluster = model.predict(data)

    return cluster[0]