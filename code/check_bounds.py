"""Exact check (rational arithmetic, standard library) of the probability bounds used for at most 12 hospitals without doubled options.

Row sizes: a two-sided (B) row has size s >= 4 and target k steps above its minimum, 2 <= k <= s-2. A one-sided (O) row has size s >= 3 and mean at most 1.
Contributions are independent 0/1 variables with total mean k. For fixed mean the worst case has all non-integral probabilities equal (Lemma in the paper),
so it is enough to try j ones and m equal probabilities."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb

@lru_cache(None)
def indep(s, kind):
    worst = F(0)
    for k in ([1] if kind == 'O' else range(2, s-1)):
        for j in range(s+1):
            for m in range(s-j+1):
                if m == 0:
                    if j == k: worst = max(worst, F(0))
                    continue
                p = F(k-j, m)
                if 0 <= p <= 1:
                    worst = max(worst, sum(comb(m, r)*p**r*(1-p)**(m-r) for r in range(m+1) if abs(j+r-k) >= 2))
    return worst

@lru_cache(None)
def coin(s):
    """B row under the coin rule: probability >= 2/3 up, <= 1/3 down, otherwise a fair coin. j = number up, m = number of coins."""
    worst = F(0)
    for k in range(2, s-1):
        for j in range(s+1):
            for m in range(s-j+1):
                lo, hi = F(2*j+m, 3), j+F(2*m+(s-j-m), 3)
                if (lo < k < hi) if m else (lo <= k <= hi):
                    worst = max(worst, sum(F(comb(m, r), 2**m) for r in range(m+1) if abs(j+r-k) >= 2))
    return worst

def parts(n, e, cap=99):
    """ways to give total spare size e to n rows, nonincreasing"""
    if n == 0: yield (); return
    for a in range(min(cap, e), -1, -1):
        for rest in parts(n-1, e-a, a): yield (a,)+rest

def worst(n, two_options):
    best = (F(0), None)
    for o in range(6, n+1):
        for b in range(0, n-o+1):
            for x in parts(b, o-(5 if two_options else 6)):
                if two_options and sum(x) == 0: continue          # some B row must have size >= 5
                for y in parts(o, o-(5 if two_options else 6)-sum(x)):
                    v = sum(indep(4+a, 'B') for a in x)+sum(indep(3+a, 'O') for a in y)
                    if two_options: v = min(v, sum(coin(4+a) for a in x))
                    if v > best[0]: best = (v, (tuple(4+a for a in x), tuple(3+a for a in y)))
    return best

if __name__ == '__main__':
    print('size  B independent      B coin rule   O independent')
    for s in range(3, 9):
        print(s, '  ', (indep(s, 'B') if s > 3 else '-'), '  ', (coin(s) if s > 3 else '-'), '  ', indep(s, 'O'))
    for s in range(4, 12):                                        # the bounds do not decrease with the size, so the largest spare size is the worst case
        assert indep(s, 'B') <= indep(s+1, 'B') and coin(s) <= coin(s+1) and indep(s-1, 'O') <= indep(s, 'O')
    for n in range(6, 14):
        for two in (True, False):
            v, at = worst(n, two); print('n =', n, 'two options' if two else 'some agent with 3 or more', v, '= %.4f' % v, at)
            if n <= 12: assert v < 1
    print('all totals below 1 for n <= 12')
