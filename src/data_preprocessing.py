import pandas as pd

def load_data(path):

    df = pd.read_csv(path)

    return df


def preprocess_data(df):

    df = df.drop("CustomerID", axis=1)
    df.rename(columns ={'Genre':'Gender'},inplace=True)

    df["Gender"] = df["Gender"].map({"Male":0,"Female":1})

    return df