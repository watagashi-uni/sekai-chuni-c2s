"""ダイジョブですか？ EXPERT"""
from song import *
from draft import path, span, trail
e = start()
guides = {g.tick / 384: g for g in e.source.longs if g.kind == 'GUIDE'}

# 4, 19, 21, 24 and 60: none of the guides begins with a lift.
# Keep the returns, the two short shakes and the eased steps at
# 60 on the floor. Only lift at an actual flicked end.
e.c.lines.clear()
for m in (4.25, 19.125, 21.25, 24.75, 60):
    g = guides[m]
    x = round(g.points[0][1])
    e.cut(m, x)
    e.cut(g.last / 384, x)
    pts = [(t, *span(a, w), True) if (t - g.tick) % 48 == 0 else (t, a, w, v)
           for t, a, w, v in path(g)]
    e.c.longs.append(Long('SLD', pts, ex=m in (4.25, 24.75),
                          air='AIR' if m in (19.125, 21.25, 60) else ''))

# 26-27: the four full-width hits each stay down at one fixed
# position. Start each HOLD on the guide within the wide hit.
# This preserves all four attacks and the rests between them.
# At 73 the lone wide head can taper freely into its guide.
for m, x, end in ((26, 0, 26.4375), (26.5, 8, 26.9375), (27, 4, 27.4375),
                  (27.5, 12, 27.875), (73, 3, 73.75)):
    w = 2 if m == 73 else 4
    e.c.longs = [l for l in e.c.longs if not (e.t(m) < l.tick < e.t(end) and l.kind == 'HLD')]
    e.clear(m, end + 1/384)
    if m == 73:
        e.slide((m, 0, 11), (m + 1/32, x, w, False),
                (m + 1/4, x, w), (end, x, w), air='AIR')
    else:
        e.hold(m, end, x, w)
# 28: the wide hits contract to the outside in three steps.
# Let the next hand land on its own pickup without rubbing.
for m, x, mid, tip in ((28.5, 0, 3, 0), (28.75, 4, 9, 12)):
    e.clear(m, m + 1/4)
    e.slide((m, x, 12), (m + 1/16, mid, 4), (m + 3/16, tip, 4))

# 30-31 and 131: each moving finger can catch the 16th on
# its own tip just after the release. Keep the strikes as gold.
for m, k in ((30.5625, 12), (31.0625, 1), (131.5625, 1)): e.kind(m, k, 'CHR')
# 80: four right lifts over the left hold, one per beat.
for m in (80, 80.25, 80.5): e.air(m, 11)

# 90-96: one hand lifts repeatedly while the guide opens to
# full width. Follow each opening with the AIR line and put the
# original up traces on it. Let the last line carry 95.75 into
# its final action at 95.875 to keep the landing at 96 visible.
e.clear(90, 98.5, ('FLK',))
for m in (90, 92.25):
    g = guides[m]
    pts = path(g)
    e.add('CHR', m, *pts[0][1:3])
    e.c.lines.append(Line('CHR', [(t, x, w, 5, t != g.tick) for t, x, w, _ in pts]))
    for n in e.source.notes:
        if n.trace and n.flick == 'U' and g.tick < n.tick < g.last and n.tick != e.t(95.75):
            e.plates((n.tick/384, *span(n.cell, n.width), 5))
# 96-98: every trace covers the centre. Keep the guide's actual
# width pulses and both pauses on one strip up to the final lift.
pts = [(t, int(x), int(w), v or t in (e.t(96.46875), e.t(97), e.t(97.46875)))
       for t, x, w, v in path(guides[96])]
e.c.longs.append(Long('SLD', pts, ex=True, air='AIR'))
# 101: three more traces under the same finger, followed by a
# separate short gold hold. Keep the gap between the two.
e.clear(101.125, 101.5)
e.hold(101.125, 101.375, 5, 6, ex=True)

# 109 and 119: two small returns and four outward guides near
# the next tap. Keep each real head and the widening strokes.
for m in (109.125, 109.375, 119.0625, 119.3125, 119.5625, 119.8125):
    g = guides[m]
    e.cut(m, round(g.points[0][1]))
    e.clear(m + 1/16, m + 3/16, ('FLK',))
    e.c.longs.append(Long('SLD', path(g)))

# 118 and 122-125: the other hand fills the offbeats beside
# the wide centre flicks. Switch hands on the left and right
# accents, including the three quick alternating pairs at 125.
e.air(118.5, 1, 'AUL')
e.long(122, 6, end=True).air = 'AIR'
for i in range(1, 11):
    e.air(122 + i/4, 6, {4: 'AUL', 8: 'AUR'}.get(i, 'AIR'))
for m, x, side in ((125, 1, 'AUL'), (125.125, 12, 'AUR'), (125.25, 1, 'AUL')):
    e.air(m, x, side)
# 131: two gold round trips. 136.1875: the last guide flashes
# sideways during the jump with no extra hold or lift.
for m, x in ((131, 12), (131.25, 1)): e.long(m, x).ex = True
e.c.crushes.extend(trail(guides[136.1875]))

# 12 and 13: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((12, 11), (13, 0)):
    e.line(m, x, m+0.5, x)
# 33 and 78: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((33.25, 0, 0), (78, 8, 11)):
    e.line(m, x, m+0.25, y)
# 34, 78 and 79: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((34, 0, 0), (78.5, 8, 11), (79, 8, 11), (79.5, 8, 11)):
    e.line(m, x, m+0.25, y)
# 37, 42 and 43: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((37.75, 0, 4), (37.75, 11, 8), (42.75, 0, 0), (42.75, 12, 12), (43.625, 0, 0),
                (43.625, 12, 8)):
    e.line(m, x, m+0.25, y)
# 111, 128 and 130: alternate the flicks, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x, y in ((111.875, 11, 8), (128.625, 0, 0), (130.625, 8, 11)):
    e.line(m, x, m+0.375, y)
save(e, 487, 31)
