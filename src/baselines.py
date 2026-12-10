"""Validation-selected baselines shared by the main experiment entry point."""
import json
import time
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier

GRIDS = {
    'logistic': [{'C': c} for c in [.01, .1, 1., 10.]],
    'tree': [{'max_depth': d} for d in [3, 5, 10, None]],
    'knn': [{'n_neighbors': n} for n in [3, 5, 9, 15]],
    'forest': [{'max_depth': d, 'min_samples_leaf': n}
               for d in [None, 10] for n in [1, 3]],
}


def model(name, params, seed):
    if name == 'logistic': return LogisticRegression(max_iter=2000, random_state=seed, **params)
    if name == 'tree': return DecisionTreeClassifier(random_state=seed, **params)
    if name == 'knn': return KNeighborsClassifier(**params)
    if name == 'forest': return RandomForestClassifier(n_estimators=100, random_state=seed, n_jobs=1, **params)
    raise ValueError(name)


def tune(x, y, numeric, train, val, test, method, seed, scorer):
    """Fit on train, choose on validation, predict test once without refitting."""
    cats = [c for c in x.columns if c not in numeric]
    best, best_score, best_params = None, -1., None
    search = []
    started = time.perf_counter()
    for params in GRIDS[method]:
        prep = ColumnTransformer([
            ('num', make_pipeline(SimpleImputer(strategy='median'), StandardScaler()), numeric),
            ('cat', OneHotEncoder(handle_unknown='ignore'), cats)])
        pipe = make_pipeline(prep, model(method, params, seed))
        pipe.fit(x.iloc[train], y[train])
        value = scorer(y[val], pipe.predict_proba(x.iloc[val])[:, 1])['macro_f1']
        search.append(dict(params=json.dumps(params), validation_macro_f1=value))
        if value > best_score:
            best, best_score, best_params = pipe, value, params
    search_seconds = time.perf_counter() - started
    started = time.perf_counter()
    p = best.predict_proba(x.iloc[test])[:, 1]
    predict_seconds = time.perf_counter() - started
    stats = dict(params=json.dumps(best_params), validation_macro_f1=best_score,
                 search_fit_validation_seconds=search_seconds, test_predict_seconds=predict_seconds,
                 seconds=search_seconds + predict_seconds, **scorer(y[test], p))
    return stats, search, p
