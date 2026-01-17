import pandas as pd
import joblib
import os
import sys

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import CLEAN_FILE, MODEL_DIR, MODEL_FILE

def train_model():
    df = pd.read_csv(CLEAN_FILE)

    X = df.drop("label", axis=1)
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        n_jobs=-1
    )

    model.fit(X_train, y_train)

    os.makedirs(MODEL_DIR, exist_ok=True)
    joblib.dump(model, MODEL_FILE)

    acc = model.score(X_test, y_test)
    print(f"✅ Model trained | Accuracy: {acc:.4f}")

if __name__ == "__main__":
    train_model()
