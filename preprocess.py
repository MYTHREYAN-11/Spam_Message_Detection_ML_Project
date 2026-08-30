from pathlib import Path
import pandas as pd

def load_dataset(path=None):
    path = path or Path(__file__).resolve().parent / "data" / "spam.csv"
    df = pd.read_csv(path, encoding="utf-8")
    df = df[["label", "message"]].dropna().drop_duplicates().reset_index(drop=True)
    df["target"] = df["label"].str.lower().eq("spam").astype(int)
    return df
