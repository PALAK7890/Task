from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, StandardScaler

from .features import engineer, power_extremes


def pipeline(model):
    """Fit grade encoding and numeric scaling on the same training rows as the model."""
    transform = ColumnTransformer(
        [("grade", OneHotEncoder(handle_unknown="ignore"), ["grade"])],
        remainder=StandardScaler(),
    )
    return make_pipeline(
        FunctionTransformer(engineer),
        FunctionTransformer(power_extremes),
        transform,
        model,
    )


def models():
    # Recompute the forest's class weights for each tree's bootstrap sample.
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
