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
