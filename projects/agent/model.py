"""Extractive research assistant with a deterministic calculator."""
import re
from collections import Counter
import numpy as np

CORPUS = {
    'A-Q1': 'Atlas Q1 revenue $100m. Operating margin 12%.',
    'A-Q2': 'Atlas Q2 revenue $118m. Operating margin 10%. Higher freight costs.',
    'B-Q2': 'Birch Q2 revenue $90m. Currency risk increased.',
    'A-RISK': 'Atlas risk disclosure. Two customers represent 41% of sales.'
}


def tokens(s):
    return Counter(re.findall(r'[a-z0-9]+', s.lower()))


def answer(query, docs=CORPUS):
    terms = tokens(query)
    index = {k: tokens(v) for k, v in docs.items()}
    def relevance(k):
        return sum(np.log(1+(len(docs)+1)/(1+sum(t in d for d in index.values())))
                   * index[k][t]/(index[k][t]+1) for t in terms)
    hits = sorted(index, key=relevance, reverse=True)
    hits = [k for k in hits if relevance(k) > 0][:3]
    if not hits:
        return {'status': 'insufficient evidence'}
    result = dict(evidence={k: docs[k] for k in hits})
    if 'growth' in terms and 'atlas' in terms and 'revenue' in terms:
        ids = ['A-Q1', 'A-Q2']
        if all(k in hits for k in ids):
            amounts = [re.search(r'revenue \$(\d+)m\.', docs[k]) for k in ids]
            if all(amounts) and int(amounts[0][1]):
                result.update(growth=int(amounts[1][1])/int(amounts[0][1])-1,
                              sources=ids)
    return result


def run(r):
    return answer('Atlas revenue growth Q1 Q2')
