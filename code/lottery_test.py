"""Random test of the conjecture (needs numpy and scipy; floating point). Fixed seeds and counts, so the output is reproducible.
Is the weight vector a convex combination of choices within 1 everywhere? usage: lottery_test.py cases_per_shape"""
import numpy as np, sys, itertools
from collections import Counter
from scipy.optimize import linprog
def run(n, a, doubles, seed, cases):
    rng = np.random.default_rng(seed); c = Counter()
    while c['tested'] < cases:
        ks = rng.choice([2, 3, 4], a, p=[.25, .4, .35]); cols, grp = [], []
        for j, k in enumerate(ks):
            seen = set()
            while len(seen) < k:
                s = rng.integers(0, n, 2) if doubles else rng.permutation(n)[:2]
                u = rng.random(); s = s[:0] if u < .1 else s[:1] if u < .2 else s          # unmatched, one position, two positions
                v = [0]*n
                for h in s: v[h] += 1
                seen.add(tuple(v))
            for v in sorted(seen): cols.append(v); grp.append(j)
        C = np.array(cols).T; g = np.array(grp); N = len(g); G = np.array([(g == j)*1 for j in range(a)])
        q = rng.random(N)**2; q /= (G@q)[g]; t = np.rint(C@q)
        r = linprog(rng.normal(size=N), A_eq=np.vstack([C, G]), b_eq=np.r_[t, np.ones(a)], bounds=(0, 1))
        if r.status:
            c['initial_status_%d' % r.status] += 1
            continue
        p = r.x; sup = [np.where((g == j) & (p > 1e-9))[0] for j in range(a)]; m = max(map(len, sup))
        if m < 2: continue
        good = [x for x in itertools.product(*sup) if (abs(C[:, list(x)].sum(1)-t) <= 1).all()]
        c['tested'] += 1; c['live%d' % m] += 1; c['with_empty'] += any(not C[:, i].any() and p[i] > 1e-9 for i in range(N)); c['nonhalf'] += bool((abs(p[(p > 1e-9) & (p < 1-1e-9)]-.5) > 1e-6).any())
        if good:
            M = np.zeros((N, len(good)))
            for i, x in enumerate(good): M[list(x), i] = 1
            f = linprog(np.r_[np.zeros(len(good)), np.ones(2*N)], A_eq=np.vstack([np.c_[M, np.eye(N), -np.eye(N)], np.r_[np.ones(len(good)), np.zeros(2*N)]]), b_eq=np.r_[p, 1])
        if not good:
            c['empty_good_set'] += 1
        elif f.status:
            c['lottery_status_%d' % f.status] += 1
        elif f.fun > 1e-6:
            c['residual_above_tolerance'] += 1
        else:
            c['within_tolerance'] += 1
    return c
if __name__ == '__main__':
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    for d in (True, False):
        tot = Counter()
        for n, a in ((3, 3), (4, 4), (5, 4), (5, 5), (6, 5), (6, 6)):
            c = run(n, a, d, 1000*n+a, K if not d else K//10); tot += c; print('doubled' if d else 'no doubled', 'hospitals', n, 'agents', a, dict(c), flush=True)
        print('TOTAL', 'doubled allowed' if d else 'no doubled options', dict(tot), flush=True)
