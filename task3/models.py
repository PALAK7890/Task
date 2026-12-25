from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, StandardScaler

from .features import engineer


def pipeline(classifier):
    preprocess = ColumnTransformer(
        [("grade", OneHotEncoder(handle_unknown="ignore"), ["grade"])],
        remainder=StandardScaler(),
    )
    return make_pipeline(FunctionTransformer(engineer), preprocess, classifier)


def models():
    logistic = LogisticRegression(class_weight="balanced", max_iter=2000)
    forest = RandomForestClassifier(
        n_estimators=250,
        min_samples_leaf=4,
        class_weight="balanced_subsample",
        random_state=42,
        n_jobs=2,
    )
    yield "logistic", pipeline(logistic)
    yield "forest", pipeline(forest)
