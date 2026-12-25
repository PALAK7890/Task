import json

from sklearn import metrics
from sklearn.model_selection import train_test_split

from .data import load
from .models import models

ALERT_THRESHOLD = 0.5


def split_data():
    readings, failures = load()
    return train_test_split(
        readings, failures, test_size=0.2, random_state=42, stratify=failures
    )


def predict(model, readings):
    scores = model.predict_proba(readings)[:, 1]
    return scores, scores >= ALERT_THRESHOLD


def evaluate(model, readings, failures):
    scores, alerts = predict(model, readings)
    return {
        "prevalence": failures.mean(),
        "average_precision": metrics.average_precision_score(failures, scores),
        "roc_auc": metrics.roc_auc_score(failures, scores),
        "accuracy": metrics.accuracy_score(failures, alerts),
        "precision": metrics.precision_score(failures, alerts, zero_division=0),
        "recall": metrics.recall_score(failures, alerts),
        "f1": metrics.f1_score(failures, alerts),
        "confusion": metrics.confusion_matrix(failures, alerts, labels=[0, 1]).tolist(),
    }


def compare():
    x_train, x_test, y_train, y_test = split_data()
    results = {}
    for name, model in models():
        model.fit(x_train, y_train)
        results[name] = {
            "train": evaluate(model, x_train, y_train),
            "test": evaluate(model, x_test, y_test),
        }
    return results


if __name__ == "__main__":
    print(json.dumps(compare(), indent=2))
