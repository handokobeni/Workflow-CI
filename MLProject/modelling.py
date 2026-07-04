"""
Kriteria 3 — modelling.py untuk MLflow Project (dijalankan via `mlflow run`).
Tanpa set_tracking_uri remote: memakai file store lokal (./mlruns) di runner CI,
sehingga model tersimpan sebagai artefak `model` pada sebuah run → dipakai
`mlflow models build-docker`.
"""
import sys
import pandas as pd
import mlflow
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

TARGET = "HeartDisease"


def main():
    n_estimators = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    max_depth = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    dataset = sys.argv[3] if len(sys.argv) > 3 else "heart_preprocessing.csv"

    data = pd.read_csv(dataset)
    X = data.drop(columns=[TARGET])
    y = data[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    with mlflow.start_run():
        model = RandomForestClassifier(
            n_estimators=n_estimators, max_depth=max_depth, random_state=42
        )
        model.fit(X_train, y_train)

        acc = accuracy_score(y_test, model.predict(X_test))
        mlflow.log_param("n_estimators", n_estimators)
        mlflow.log_param("max_depth", max_depth)
        mlflow.log_metric("accuracy", acc)
        mlflow.sklearn.log_model(model, "model", input_example=X_train.iloc[:5])
        print(f"[OK] accuracy = {acc:.4f}")


if __name__ == "__main__":
    main()
