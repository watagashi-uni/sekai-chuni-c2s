"""ダンサーインザバニー MASTER"""
from song import *
from draft import trail
e = start()

# 3: three touches in eight ticks lead each hand inward from
# the held stem. Move directly into the two waving arms.
e.clear(3.625, 3.8)
for m, x, mid, key in ((3.625, 11, 9, 8), (3.75, 3, 4, 5)):
    a = e.long(m, x, end=True)
    b = e.long(m+4/384, key)
    a.points.extend([(e.t(m)+4, mid, 3, False),
                     (e.t(m)+8, key, 3, True), *b.points[1:]])
    a.air = b.air
    e.c.longs.remove(b)

# 9-15: plain traces sit on the ends; directional traces are the
# outward releases in the reprise. The opposite taps still lift.
for m, way in ((9, ''), (11, ''), (13, 'AUL'), (15, 'AUR')):
    for i in range(4):
        a = m+i/4+.125
        e.clear(a, a+.01, ('FLK',))
        if way:
            next(l for l in e.c.longs if l.last == e.t(a)).air = way
# 26: the two wide directional traces are side lifts from these
# short tips, while the longer strip is held by the other hand.
for m, way in ((26.625, 'AUR'), (26.875, 'AUL')):
    e.cut(m, 7)
    e.long(m, 7, end=True).air = way

# 20: each real tap is the start, two ticks before the hidden arm.
for m, x, y in ((20.125, 5, 3), (20.375, 7, 9)):
    e.cut(m, x)
    l = e.long(m, y)
    l.points[0] = (e.t(m), x, 4, True)
    l.points.insert(1, (e.t(m)+2, y, 4, False))

# 23-24, 28, 31, 40, 42 and 46: use each gold strike as the
# head of the coincident silent layer, once. Keep all four holds.
for m, x in ((23, 1), (23.25, 11), (23.5, 3), (23.75, 8),
             (24, 1), (28, 5), (31.5, 11), (40, 5), (42.25, 7), (46.25, 5)):
    e.cut(m, x)
    e.long(m, x).ex = True
# 24: the next broad trace opens the vibrating fork. Allow
# the second hand to join on its own half, clear of the relay.
l = e.long(24, 1)
l.points = [(t, 5, 3, True) if t == e.t(24.5) else (t, x, w, v)
            for t, x, w, v in l.points]
l = e.long(24.5, 7)
l.points[0] = (l.tick, 8, 3, True)
l.ex = True
# 28: at the two centre turns strike the free side of the panel.
for m, x in ((28.25, 4), (28.5, 8)):
    n = e.note(m, 7)
    n.cell, n.width = x, 4

# 30-31: each successive outward strike lifts. The single-tick
# later all-lane upward trace is already covered by the double up.
e.clear(31, 31.02, ('FLK',))
for m, x, way in ((30.75, 7, 'AIR'), (30.875, 4, 'AUL'), (30.875, 9, 'AUR')):
    e.note(m, x).air = way

# 34: two existing hands go around the small loop and split
# outwards. Preserve its silent centre expansion as an outline.
a, b = e.long(34, 1), e.long(34.25, 12)
b.ex = True
b.points = [p for p in b.points if p[0] < e.t(34.5)]
g = next(l for l in e.source.longs if l.tick == e.t(34.25))
e.c.crushes.extend(c for c in trail(g) if c.tick >= e.t(34.48))
for l, x, edge in ((a, 5, 0), (b, 9, 9)):
    wing = e.long(34.5, x)
    l.points = [p for p in l.points if p[0] < wing.tick] + wing.points
    l.points.append((e.t(34.75)+4, edge, 7, True))
    e.c.longs.remove(wing)
e.clear(34.75, 34.8)
# 36: the same flash from a single stem. The free hand takes
# the left gold trace while the held hand finishes on the right.
e.clear(36.75, 36.8)
e.long(36, 10).points.append((e.t(36.75)+4, 9, 7, True))
e.add('CHR', 36.75+4/384, 0, 7)

# 40: restore the very short stripes preceding the two scroll
# jumps. The last three stripes already have horizontal marks.
for g in e.source.longs:
    if e.t(40) < g.tick < e.t(40.5) and not g.head and not g.end:
        e.c.crushes.extend(trail(g))

# 41-47: take wide strikes on the free side of the support.
# Preserve the widening run of 238 ms side lifts; the other
# hand covers each intervening floor hit.
for m, x, w in ((41.75, 0, 12), (42.75, 0, 11), (45.25, 0, 12),
                (45.75, 4, 12), (46.75, 5, 11)):
    n = e.note(m, 7)
    n.cell, n.width = x, w
e.note(45, 1).width = 8
e.long(45, 9).ex = True
for i in range(4):
    e.note(43+i/8, 13).air = 'AUR'
    e.note(47+i/8, 1).air = 'AUL'

# 48: one centre strike feeds both halves, not two extra heads.
# Keep both pairs of side lifts leading to the double up.
e.cut(48.5, 7)
for l in e.c.longs:
    if l.tick == e.t(48.5):
        l.points[0] = (l.tick, 5 if l.points[-1][1] == 0 else 8, 3, True)
    if l.tick == e.t(48.75):
        l.air = 'AUL' if l.points[0][1] == 0 else 'AUR'
# 21, 43, 47-48: 79 ms after the moving edge on the same key.
# 36: the neighbouring long can also brush the left up.
for m, x in ((21.25, 5), (36+190/384, 1), (43.75, 2), (47.75, 12), (48.375, 4)):
    e.kind(m, x, 'CHR')
# 52: play the wide strike with the free hand to the left of the
# ending centre strip. A second press at the tip itself is lost.
e.note(52.375, 0).width = 4
# 56: alternate the two last outward swipes.
e.note(56.875, 6).air = 'AUR'

# 31: keep the right hand up from the hold release to the next slide
# while the left follows the long note.
e.line(31.375, 12, 31.5, 11)
# 41: sustain the central slide release over the rest and land on the
# tap.
e.line(41, 0, 41.25, 0)
# 49-54: keep both hands up from the slide releases to the next pair of
# hits.
for m, x, y in ((49+7/12, 4, 0), (49+7/12, 12, 7), (49+5/6, 1, 4), (49+5/6, 9, 12), (50+7/12, 4, 0),
                (50+7/12, 12, 7), (50+5/6, 1, 5), (50+5/6, 9, 11), (53+7/12, 1, 3), (53+7/12, 9, 9),
                (53+5/6, 4, 0), (53+5/6, 12, 7), (54+7/12, 1, 3), (54+7/12, 9, 9)):
    e.line(m, x, m+1/6, y)
# 54: carry both slide releases to the left in parallel across the
# rest.
e.line(54+5/6, 4, 55, 0)
e.line(54+5/6, 12, 55, 7)
save(e, 841, 30)
