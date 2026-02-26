from collections import Counter
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from scipy.spatial.distance import jensenshannon

COL_CHANNEL = "channel"
COL_CUSTOMER_TYPE = "customer_type"
COL_TEXT = "ticket_text"

def _normalize(counter):
    total = sum(counter.values()) or 1
    return {k: v / total for k, v in counter.items()}

def js_divergence(a, b):
    keys = sorted(set(a) | set(b))
    pa = np.array([a.get(k, 0) for k in keys])
    pb = np.array([b.get(k, 0) for k in keys])
    return float(jensenshannon(pa, pb))

def channel_drift(df_a, df_b):
    a = _normalize(Counter(df_a[COL_CHANNEL].astype(str)))
    b = _normalize(Counter(df_b[COL_CHANNEL].astype(str)))
    return js_divergence(a, b), a, b

def customer_type_drift(df_a, df_b):
    a = _normalize(Counter(df_a[COL_CUSTOMER_TYPE].astype(str)))
    b = _normalize(Counter(df_b[COL_CUSTOMER_TYPE].astype(str)))
    return js_divergence(a, b), a, b

def keyword_drift(df_a, df_b):
    text_a = df_a[COL_TEXT].astype(str)
    text_b = df_b[COL_TEXT].astype(str)

    vec = TfidfVectorizer(stop_words="english", max_features=50)
    X = vec.fit_transform(list(text_a) + list(text_b))

    Xa = X[:len(text_a)].mean(axis=0).A1
    Xb = X[len(text_a):].mean(axis=0).A1

    Xa /= (Xa.sum() + 1e-9)
    Xb /= (Xb.sum() + 1e-9)

    return float(jensenshannon(Xa, Xb))
