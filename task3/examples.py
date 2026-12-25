"""Show how both classifiers handle the same two held-out readings."""

import json

from .evaluate import predict, split_data
from .models import models


def examples():
    train, test, y_train, y_test = split_data()
    # Choose one row per class before inspecting either model's predictions.
    indices = [y_test[y_test == label].index[0] for label in (0, 1)]
    readings = test.loc[indices]
    cases = [
        {"input": row, "actual_failure": int(y_test.loc[index]), "predictions": {}}
        for index, row in zip(indices, readings.to_dict("records"), strict=True)
    ]
    for name, model in models():
        model.fit(train, y_train)
        scores, alerts = predict(model, readings)
        for case, score, alert in zip(cases, scores, alerts, strict=True):
            case["predictions"][name] = {
                "score": round(float(score), 4),
                "alert": bool(alert),
            }
    return cases


if __name__ == "__main__":
    print(json.dumps(examples(), indent=2))
