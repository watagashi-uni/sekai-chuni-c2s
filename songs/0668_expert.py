"""ネクラチューンサーカス EXPERT"""
from song import *
e = start()
guides = [g for g in e.source.longs if g.kind == 'GUIDE']

# 0-3, 9, 13, 48-53, 77 and 96-101: each quick stroke
# can be swept in one motion. Follow the direction of travel
# even on the inward runs at 9, without another press.
for n in e.c.notes:
    if n.kind == 'FLK' and n.tick // 384 == 9:
        n.flick = 'L' if e.t(9.25) < n.tick < e.t(9.5) else 'R'

# 9 + 5/12: round the last leftward trace toward the centre
# so both intervals still cover three keys in a single sweep.
e.place(9 + 5/12, 8, 6, 4)

# 34, 38 and 66: carry the lifts across the rests. Both
# halves of the flashing strips at 66 land on one gold hit.
e.c.lines.clear()
e.line(34, 8, 34.5, 1)
e.line(38, 8, 38.5, 12)
for k in (1, 12): e.line(66, k, 67)

# 56, 60, 104, 108 and 112: the holds are joined by guides
# only 30 ms long. Each new position starts on a trace or
# has no head. Follow both hands continuously through the stops
# and quick switches, including the two central overlaps at 112.
for m in (56, 60, 104, 108, 112):
    e.c.longs = [l for l in e.c.longs if not e.t(m) <= l.tick < e.t(m+1)]
    e.clear(m, m+1)
    for right in (False, True):
        strokes = [g for g in guides if e.t(m) <= g.tick < e.t(m+1)
                   and (g.points[0][1] > 6) == right]
        pts = []
        for g in strokes:
            pts.append((g.tick, round(g.points[0][1]), 4, not pts))
            pts.append((g.last, round(g.points[-1][1]), 4, True))
        pts.append((e.t(m+1), pts[-1][1], 4, True))
        e.c.longs.append(Long('SLD', pts, ex=strokes[0].ex, air='AIR'))

# 88-89: each outer stroke starts on a normal tap. Slide
# slowly out from beside the wide hold without lifting.
for m, x, mid, end in ((88.25, 7, 9, 12), (89.25, 5, 3, 0)):
    e.cut(m, x)
    e.cut(m + .5, end)
    e.glide(4, (m, x), (m + .25, mid), (m + .5, end))

# 4-13, 47, 51, 63-65, 75-82, 87 and 95-99: the lifts
# pulse a beat apart. The other hand covers the intervening
# taps at 98. Keep all three pairs of widening side accents.
for m, k in ((7.75, 12), (11.75, 5), (13.75, 4), (65, 1),
             (75.75, 1), (78, 5), (78.25, 3), (82, 4), (82.25, 1),
             (87.5, 0), (87.75, 0), (98, 9), (98.75, 11)):
    e.air(m, k)
for m in (4.75, 95): e.air(m, 1, 'AUL')
for m in (47, 51, 51.25, 63, 63.25, 76, 76.25, 99, 99.25):
    e.air(m, 1, 'AUL')
    e.air(m, 12, 'AUR')

# 111: start with the two side lifts. The next two pairs
# sweep outwards along the short guides before coming back.
for k, d in ((4, 'AUL'), (8, 'AUR')):
    e.air(111, k, d)
    e.air(111.5, k, '')

# 17: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(17, 8, 17.5, 8)
# 26-32: bring each raised hand back on its next tap after the gap.
for m, x, y in ((26, 11, 8), (26.25, 0, 0), (28, 11, 8), (28.25, 0, 0), (30, 0, 4), (30.25, 11, 11),
                (32, 0, 4), (32.25, 11, 11)):
    e.line(m, x, m+0.25, y)
# 54 and 102: alternate the flicks, starting on the left. Leave the
# long notes to the opposite hand.
for m, x, y in ((54.5, 4, 4), (102.5, 11, 7)):
    e.line(m, x, m+0.25, y)
# 98: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x in ((98.25, 11), (98.5, 0)):
    e.line(m, x, m+0.25, x)
# 113, 114 and 116: keep both hands up from the lifts to the next pair
# of hits.
for m, x, y in ((113.25, 0, 0), (113.25, 8, 8), (114, 0, 0), (114, 8, 11), (116.875, 0, 3),
                (116.875, 11, 9)):
    e.line(m, x, m+0.25, y)
save(e, 668, 31)
