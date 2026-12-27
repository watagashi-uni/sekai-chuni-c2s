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
# PJSK judges one head. Keep that strip under one hand. The other
# takes each pair of traces in the direction of the last side flick.
for m, key, way in ((66, 6, 'R'), (68, 10, 'L'), (74, 10, 'L'), (76, 6, 'R')):
    for d in (84, 180, 276):
        e.drop(m + d/384, key, end=True)
        for n in e.c.notes:
            if n.kind == 'FLK' and e.t(m) + d < n.tick <= e.t(m) + d + 12: n.flick = way
# 89.5: one uninterrupted left swipe off the right edge. The hand
# already reaches it on the preceding curve. Do not start a second SLIDE.
e.swipe(89.5 + 8/384, 13, 'L')

# 35.875-36.4: all three brushes start on the right. The last
# one runs straight into the gold middle pickup.
for m in (35.875, 36.125, 36.375):
    e.flow(m, m+1/32)

# 62: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(62, 1, 62.25, 4)
save(e, 160, 31)
