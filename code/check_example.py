"""Exact check of the example with 43 hospitals (standard library only)."""
from fractions import Fraction as F
from itertools import product
N = 14
opts, w, prio, cap = {}, {}, {}, {'R': 12}                       # options best first; priorities highest first
for i in range(N):
    A, B, C, a, b, c = (x+str(i) for x in 'ABCabc')
    cap.update({A: 2, B: 1, C: 1})
    opts[b], w[b] = [(A, 'R'), (B, B)], [F(6, 7), F(1, 7)]
    opts[c], w[c] = [(A, B), (C, C)], [F(5, 7), F(2, 7)]
    opts[a], w[a] = [(A, C)], [F(3, 7)]                          # remaining weight 4/7: unmatched
    prio[A], prio[B], prio[C] = [a, c, b], [b, c], [c, a]
prio['R'] = ['b'+str(i) for i in range(N)]
# 1. loads
assert {h: sum(w[g][k]*o.count(h) for g in opts for k, o in enumerate(opts[g])) for h in cap} == cap
# 2. local choices within one of (2,1,1)
ok = [(x, y, z) for x, y, z in product((0, 1), repeat=3)          # 1 = first option
      if abs(x+y+z-2) <= 1 and abs(2*(1-x)+y-1) <= 1 and abs(2*(1-y)+z-1) <= 1]
assert ok and all(x == 1 for x, y, z in ok)
print('local choices (b,c,a first options):', ok, '-> R receives', N, 'for target 12')
# 3. domination: each option is worst in its couple's tight row, or worst at a full hospital
for g in opts:
    for k, o in enumerate(opts[g]):
        own = sum(w[g]) == 1 and k == len(opts[g])-1
        hosp = [h for h in set(o) if max((prio[h].index(q), m) for q in opts for m, u in enumerate(opts[q]) if h in u) == (prio[h].index(g), k)]
        assert own or hosp, (g, k)
# 4. the local equations determine the weights: x+y+z=2, 2-2x+y=1, 2-2y+z=1
def det(m): return m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])-m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])+m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0])
assert det([[1, 1, 1], [-2, 1, 0], [0, -2, 1]]) == 7
print('weights are a dominating extreme point')

def stable(opts, rank, ch, q):
    """BIS stability, conditions (S2) and (S3) of the paper, for couples. opts[g]: pairs, best first; rank[h][(g,m)]: priority of member m of couple g at h (small = high)."""
    inc = {h: [(g, m) for g, k in ch.items() if k is not None for m in (0, 1) if opts[g][k][m] == h] for h in q}
    if any(len(inc[h]) > q[h] for h in q): return False
    for g, k in ch.items():
        cur = opts[g][k] if k is not None else (None, None)
        for o in opts[g][:len(opts[g]) if k is None else k]:
            if o[0] != o[1]:
                if all(cur[m] == o[m] or len(inc[o[m]]) < q[o[m]] or any(rank[o[m]][z] > rank[o[m]][g, m] for z in inc[o[m]]) for m in (0, 1)): return False
            else:
                h = o[0]; free = q[h]-len(inc[h]); r = max(rank[h][g, 0], rank[h][g, 1]); low = [z for z in inc[h] if rank[h][z] > r]; own = h in cur
                if free >= 2 or (free == 1 and (own or low)): return False
                if free == 0 and ((own and low) or len(low) >= 2 or any((z[0], 1-z[1]) in inc[h] for z in low)): return False
    return True
rank = {h: {(g, m): 2*i+m for i, g in enumerate(prio[h]) for m in (0, 1)} for h in prio}
# 5. a stable matching with the original seats: every c at (A,B), every a at (A,C), every b unmatched
ch = {g: (None if g[0] == 'b' else 0) for g in opts}
assert stable(opts, rank, ch, cap); print('stable with the original seats: True')
# sanity of the stability test: it must reject some matchings
bad = dict(ch); bad['a0'] = None; assert not stable(opts, rank, bad, cap)
# 6. variant with two seats at every B and C and a top-priority single there: same conclusion
ok2 = [(x, y, z) for x, y, z in product((0, 1), repeat=3) if abs(x+y+z-2) <= 1 and abs(1+2*(1-x)+y-2) <= 1 and abs(1+2*(1-y)+z-2) <= 1]
assert ok2 == ok; print('variant with two seats everywhere: same local choices')
