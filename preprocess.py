import pandas as pd
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import TRAIN_FILE, TEST_FILE, PROCESSED_DIR, CLEAN_FILE

def preprocess():
    train = pd.read_csv(TRAIN_FILE)
    test = pd.read_csv(TEST_FILE)

    df = pd.concat([train, test], ignore_index=True)

    drop_cols = ["id", "proto", "service", "state", "attack_cat"]
    df.drop(columns=[c for c in drop_cols if c in df.columns], inplace=True)

    df["label"] = df["label"].astype(int)
    df.fillna(0, inplace=True)

    os.makedirs(PROCESSED_DIR, exist_ok=True)
    df.to_csv(CLEAN_FILE, index=False)

    print("✅ Preprocessing completed")
    print(f"Saved at: {CLEAN_FILE}")

if __name__ == "__main__":
    preprocess()
