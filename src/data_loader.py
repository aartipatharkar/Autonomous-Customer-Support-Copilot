import pandas as pd
import os

def load_data():

    base_path = os.path.dirname(
        os.path.dirname(__file__)
    )

    file_path = os.path.join(
        base_path,
        "data",
        "twcs.csv"
    )

    # Load only first 10,000 rows
    df = pd.read_csv(
        file_path,
        nrows=10000
    )

    df = df[['text']]

    df = df.dropna()

    return df
