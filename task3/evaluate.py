import json

from sklearn import metrics
from sklearn.model_selection import train_test_split

from .data import load
from .models import models


def split_data():
    """Keep the same held-out rows for the benchmark and the worked examples."""
    x, y = load()
    return train_test_split(x, y, test_size=0.2, random_state=42, stratify=y)


def predict(model, x):
    """Return the failure-class scores and the alerts at the fixed cutoff."""
    scores = model.predict_proba(x)[:, 1]
    return scores, scores >= 0.5


def ranking(y, scores):
    """Use continuous scores so ranking metrics are independent of the alert cutoff."""
    return {
        "prevalence": y.mean(),
        "average_precision": metrics.average_precision_score(y, scores),
        "roc_auc": metrics.roc_auc_score(y, scores),
    }


def evaluate(model, x, y):
    scores, alerts = predict(model, x)
    return {
        **ranking(y, scores),
        "accuracy": metrics.accuracy_score(y, alerts),
        "precision": metrics.precision_score(y, alerts, zero_division=0),
        "recall": metrics.recall_score(y, alerts),
        "f1": metrics.f1_score(y, alerts),
        "confusion": metrics.confusion_matrix(y, alerts, labels=[0, 1]).tolist(),
    }


def compare():
    train, test, y_train, y_test = split_data()
    for name, model in models():
        model.fit(train, y_train)
        yield (
            name,
            {
                "train": evaluate(model, train, y_train),
                "test": evaluate(model, test, y_test),
            },
        )


if __name__ == "__main__":
    print(json.dumps(dict(compare()), indent=2))
