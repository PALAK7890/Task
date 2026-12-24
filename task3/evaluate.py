import json

from sklearn import metrics
from sklearn.model_selection import train_test_split

from .data import load
from .models import models


def ranking(y, scores):
    return {
        "prevalence": y.mean(),
        "average_precision": metrics.average_precision_score(y, scores),
        "roc_auc": metrics.roc_auc_score(y, scores),
    }


def evaluate(model, x, y):
    scores = model.predict_proba(x)[:, 1]
    alerts = scores >= 0.5
    return {
        **ranking(y, scores),
        "accuracy": metrics.accuracy_score(y, alerts),
        "precision": metrics.precision_score(y, alerts, zero_division=0),
        "recall": metrics.recall_score(y, alerts),
        "f1": metrics.f1_score(y, alerts),
        "confusion": metrics.confusion_matrix(y, alerts, labels=[0, 1]).tolist(),
    }


def compare():
    x, y = load()
    train, test, y_train, y_test = train_test_split(
        x, y, test_size=0.2, random_state=42, stratify=y
    )
    for name, model in models():
        model.fit(train, y_train)
        yield name, {
            "train": evaluate(model, train, y_train),
            "test": evaluate(model, test, y_test),
        }


if __name__ == "__main__":
    print(json.dumps(dict(compare()), indent=2))
