"""ショウタイム・ルーラー APPEND"""
from song import *
e = start()
def two(m, key): return [l for l in e.c.longs if l.tick == e.t(m) and l.points[0][1] <= key < sum(l.points[0][1:3])]
# 9.75, 11.75: a wide long note whose head PJSK does not judge, under a critical tap: the tap is its head.
for m, key in ((9.75, 10), (11.75, 5)): e.cut(m, key); e.long(m, key).ex = True
# Slides that start on a trace, at the end of a swipe (and after it): an ExTAP, the hand is there already.
for m, key in ((17, 9), (19, 5), (21, 13), (23, 2), (41, 9), (43, 5), (45, 13), (47, 2), (81, 9), (83, 5), (85, 13)): e.long(m + 348/384, key).ex = True
e.long(36 + 156/384, 8).ex = True
# 32.5: a hand has two slides that start as one and end side by side: one, as wide as the two.
for key, air in ((6, 'AUL'), (10, 'AUR')):
    a, b = sorted(two(32.5, key), key=lambda l: l.air == 'AIR')
    both = [(t, min(c, b.at(t)[0]), max(c + w, sum(b.at(t))), shown) for t, c, w, shown in a.points]
    a.points = [(t, round(x) if shown else x, round(y - x) if shown else y - x, shown) for t, x, y, shown in both]
    e.c.longs.remove(b)
# 39-40.5: two slides on the same keys that part at 40, on a trace: one hand has them both up to there,
# then the other takes the left one, an ExTAP.
e.drop(40.5, 3, end=True); e.hold(40, 40.5, 1, 5, ex=True, air='AIR')
# 57, 59: two halves of one slide: no gap between them
for m, key, key2 in ((57, 2, 8), (59, 2, 8)):
    a, b = e.long(m, key), e.long(m, key2)
    b.points = [(b.tick, 5, 6, True)] + [(t, sum(a.at(t)), c + w - sum(a.at(t)), shown) if t < e.t(m + .25) else (t, c, w, shown) for t, c, w, shown in b.points[1:]]
# 66, 68, 74, 76: four slides on the same keys, of which three peel off one after another into a swipe across.
# PJSK judges one head for them: one hand holds that one, the other swipes, from where each of them ended.
for m, key, key2, swipes in ((66, 5, 4, ((4, 4), (4, 5), (3, 8))), (68, 10, 12, ((8, 4), (7, 5), (5, 8))), (74, 10, 12, ((8, 4), (7, 5), (5, 8))), (76, 5, 4, ((4, 4), (4, 5), (3, 8)))):
    for d, (cell, w) in zip((84, 180, 276), swipes):
        # each swipe 0.02 s a step: dense, a SLIDE from where the slide ended through its traces
        a = m + d/384; e.drop(a, cell + 2, end=True)
        run = sorted((n for n in e.c.notes if n.kind == 'FLK' and e.t(a) < n.tick <= e.t(a) + 40), key=lambda n: n.tick)
        e.c.notes = [n for n in e.c.notes if not any(n is x for x in run)]
        e.slide((a, cell, w), *((n.tick / 384, n.cell, n.width, n is run[-1]) for n in run), ex=True)
save(e, 160, 31)
