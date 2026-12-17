"""The market with 43 hospitals has only one dominating solution (numerical cross-check of the hand proof; needs scipy).
One block has weights b1 (A,R), b2 (B,B), c1 (A,B), c2 (C,C), a1 (A,C). Every entry needs a certificate. We run through all combinations of certificates.
The certificate 'R' of b1 is not analysed further: it says that R is full. Claim: b1 <= 6/7 always, and without 'R' the block is (6,1,5,2,3)/7."""
import itertools, numpy as np
from scipy.optimize import linprog
V = ['b1', 'b2', 'c1', 'c2', 'a1']; ix = {v: i for i, v in enumerate(V)}
rows = {'b': ({'b1': 1, 'b2': 1}, 1, ['b1', 'b2']), 'c': ({'c1': 1, 'c2': 1}, 1, ['c1', 'c2']), 'a': ({'a1': 1}, 1, ['a1']),        # coefficients, capacity, order from best to worst
        'A': ({'a1': 1, 'c1': 1, 'b1': 1}, 2, ['a1', 'c1', 'b1']), 'B': ({'b2': 2, 'c1': 1}, 1, ['b2', 'c1']), 'C': ({'c2': 2, 'a1': 1}, 1, ['c2', 'a1'])}
vec = lambda c: np.array([c.get(v, 0) for v in V], float)
Aub = np.array([vec(r[0]) for r in rows.values()]); bub = np.array([r[1] for r in rows.values()], float)
cert = {v: [k for k, r in rows.items() if v in r[0]]+(['R'] if v == 'b1' else []) for v in V}
main = np.array([6, 1, 5, 2, 3])/7; n = {True: 0, False: 0}; top = 0
for cs in itertools.product(*(cert[v] for v in V)):
    Aeq, beq, ub = [], [], np.ones(5)
    for v, k in zip(V, cs):
        if k == 'R': continue
        c, q, order = rows[k]; Aeq.append(vec(c)); beq.append(q)
        for w in order[order.index(v)+1:]: ub[ix[w]] = 0                      # nothing with positive weight may rank below v
    hi = [linprog(-e, Aub, bub, np.array(Aeq), beq, list(zip([0]*5, ub))) for e in np.eye(5)]
    if hi[0].status == 2: continue
    lo = [linprog(e, Aub, bub, np.array(Aeq), beq, list(zip([0]*5, ub))) for e in np.eye(5)]
    assert all(r.status == 0 for r in hi+lo); n['R' in cs] += 1; top = max(top, -hi[0].fun)
    if 'R' not in cs: assert np.allclose([-r.fun for r in hi], main) and np.allclose([r.fun for r in lo], main)
assert n[False] and top < 6/7+1e-9
print('feasible certificate combinations without R:', n[False], '(all give the block of the paper); with R:', n[True], '; largest b1 =', top, ' 6/7 =', 6/7)
