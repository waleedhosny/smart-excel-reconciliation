from decimal import Decimal, InvalidOperation
from collections import Counter
import pandas as pd


def reconcile(left, right):
    """Match unique reference, currency and amount combinations; flag ambiguity."""
    def prepare(frame):
        keys = []
        for ref, currency, amount in frame[['reference','currency','amount']].itertuples(index=False, name=None):
            try:
                if pd.isna(ref) or pd.isna(currency) or not str(ref).strip() or not str(currency).strip():
                    raise ValueError()
                value = Decimal(str(amount))
                if not value.is_finite(): raise ValueError()
                keys.append((str(ref).strip(), str(currency).strip().upper(), value))
            except (InvalidOperation, ValueError): keys.append(None)
        return keys
    a,b = prepare(left),prepare(right)
    ca,cb = Counter(a),Counter(b)
    def result(frame, keys, own, other):
        out = frame.copy()
        out['status'] = ['Invalid' if k is None else 'Duplicate / review' if own[k]>1 or other[k]>1 else 'Matched' if other[k]==1 else 'Unmatched' for k in keys]
        return out
    return result(left,a,ca,cb),result(right,b,cb,ca)
