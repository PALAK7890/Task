import json

from .evaluate import predict, split_data
from .models import models


def examples():
    x_train, x_test, y_train, y_test = split_data()

    # Keep the first test reading for each class, healthy first.
    labels = y_test.drop_duplicates().sort_values()
    readings = x_test.loc[labels.index]
    cases = [
        {
            "input": readings.loc[index].to_dict(),
            "actual_failure": label,
            "predictions": {},
        }
        for index, label in labels.items()
    ]

    for name, model in models():
        model.fit(x_train, y_train)
        scores, alerts = predict(model, readings)
        for case, score, alert in zip(cases, scores, alerts, strict=True):
            case["predictions"][name] = {
                "score": round(float(score), 4),
                "alert": bool(alert),
            }
    return cases


if __name__ == "__main__":
    print(json.dumps(examples(), indent=2))
