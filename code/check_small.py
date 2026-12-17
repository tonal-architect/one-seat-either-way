"""(1) grid check of Lemma (one-sided rows of size 3 or 4 fail with probability at most 1/8); (2) the four-agent example of two clashing decisions. Exact."""
from fractions import Fraction as F
from itertools import product
# law of an agent with range c: probabilities on 0..c. fail = total >= 3, mean <= 1. Grid of twelfths.
g = 12
def laws(c): return [l for l in product(range(g+1), repeat=c) if sum(l) <= g]          # l[v-1] = weight on v
top = {}
for shape in ((1, 1, 1), (2, 1), (1, 1, 1, 1), (2, 1, 1), (2, 2)):
    best = F(0)
    for ls in product(*map(laws, shape)):
        if sum(v*x for l in ls for v, x in enumerate(l, 1)) > g: continue
        p = 0
        for vs in product(*(range(c+1) for c in shape)):
            if sum(vs) >= 3:
                q = 1
                for l, v in zip(ls, vs): q *= l[v-1] if v else g-sum(l)
                p += q
        best = max(best, F(p, g**len(shape)))
    top[shape] = best; assert best <= F(1, 8)
print({k: str(v) for k, v in top.items()})
O = [[(), (3, 1)], [(2, 0), (3, 1)], [(3,), (2, 1)], [(3, 2), (1, 0)]]; p = [F(1, 3), F(1, 6), F(1, 3), F(1, 6)]; t = [1, 1, 2, 2]
assert [sum((1-p[j])*O[j][0].count(h)+p[j]*O[j][1].count(h) for j in range(4)) for h in range(4)] == t
good = [x for x in product((0, 1), repeat=4) if all(abs(sum(O[j][x[j]].count(h) for j in range(4))-t[h]) <= 1 for h in range(4))]
assert not any(x[0] and x[1] for x in good)
L = [(1,0,0,0), (1,0,0,0), (0,1,0,0), (0,0,1,0), (0,0,1,0), (0,0,0,1)]
assert all(x in good for x in L) and [F(sum(x[j] for x in L), 6) for j in range(4)] == p
print('two clashing decisions, and an exact lottery over good choices: verified')
