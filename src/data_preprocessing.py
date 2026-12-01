import pandas as pd

def preprocess_data(data):
    data = data.drop_duplicates()
    data = data.fillna(data.mean(numeric_only=True))
    return data