"""ヘイヴン MASTER"""
from song import *
from draft import glide_points, path, span

e = start()

# m16: keep the three wide gold strikes over the right slide.
# The left hand takes them before its own narrow strip starts.

# m21/55: a single gold strike opens into two headless slides
# with real releases. Both branches share that gold head.
for m in (21.5625, 55.25):
    e.cut(m, 8)
    for l in e.c.longs:
        if l.tick == e.t(m):
            l.ex = True

# m25-29: one hand stays on the broad arc. The other lifts on
# the outside beats and follows each slow diagonal all the way
# across, even where the two middle traces pass under the arc.
for m, x, end, key in ((25.375, 12, 25.75, 8), (25.875, 11, 26.25, 7),
                       (27.375, 1, 27.75, 5), (27.875, 3, 28.25, 7)):
    e.kind(m, x, 'CHR')
    e.line(m, x, end, key)
# Put the relays on the moving hand. Restore the broad hand's
# original easing where the draft absorbed these traces.
e.long(25, 8).points = path(next(l for l in e.source.longs if l.tick == e.t(25)))
for m, x, end, way in ((26, 11, 0, 'AUL'), (28, 0, 11, 'AUR')):
    e.clear(m + .8, m + 1.01, ('FLK',))
    l = e.long(m + .75, x, end=True)
    mid = 5 if x == 11 else 6
    knots = [(e.t(m + .75), x), (e.t(m + .875), mid), (e.t(m + 1), end)]
    l.points.extend(glide_points(knots, 5, set())[1:])
    l.air = way

# m33: both hands brush back the other way 26 ms after their
# slides release. Keep the detached traces as a pair of flicks.
for m, way in ((33.140625, 'L'), (33.640625, 'R')):
    for x in (3, 9):
        n = e.note(m, x)
        n.kind, n.flick = 'FLK', way

# m21/34/35/42/48 and the repeated swipes after m51: restore the middle traces in the 17 ms
# brushes. When the last note is an actual long head, guard it.
for m, directions in ((21.25, 'RL'), (34.375, 'L'), (34.4375, 'L'),
                      (35.9375, 'L'), (42.375, 'R'), (42.4375, 'R'),
                      (48.125, 'LR'), (51.75, 'R'), (51.9375, 'R'),
                      (52.125, 'R'), (53.5, 'R'), (53.75, 'R'),
                      (61.25, 'L'), (61.5, 'L'), (61.75, 'L'), (66.375, 'RL')):
    marks = sorted((n for n in e.source.notes if n.trace and n.tick == e.t(m)+4),
                   key=lambda n: n.cell)
    assert len(marks) == len(directions)
    for mark, way in zip(marks, directions):
        e.add('FLK', m + 1/96, *span(mark.cell, mark.width), flick=way)
for m in (34.4375, 42.4375, 52.125):
    e.long(m + 2/96, 8).ex = True

# m37/41/51: stay in the direction of travel for the whole
# stroke. The right upbeats in m51 belong to the other hand.
for m, x, way in ((37.7552, 4, 'L'), (41.6328, 4, 'L'),
                   (51.7708, 5, 'R'), (51.9583, 5, 'R')):
    e.note(m, x).flick = way

# m50: both headless short holds share the opening taps and
# continue straight through the jump to the two gold traces.
# Keep the hands down instead of asking for blind re-strikes.
e.c.crushes.clear()
for x in (0, 9):
    e.cut(50.125, x)
    e.cut(50.5, x)
    e.drop(50.125, x)
    e.hold(50.125, 50.5, x, 7, ex=True)

# m53/61: sweep with the directional taps and through the
# follow-up traces. No airborne hand during the same stroke.
for m, x in ((53.25, 8), (53.5, 8), (53.75, 10),
             (61.25, 7), (61.5, 6), (61.75, 4)):
    e.air(m, x, '')

# m59: brush out from the shared release into two real heads
# four ticks later. Include the two outside cells: a narrow
# finger sweeping to the rim can otherwise skip the last flick.
e.place(59 + 146/384, 1, 0, 5)
e.place(59 + 146/384, 14, 11, 5)
for x in (0, 13):
    e.long(59 + 148/384, x).ex = True

# 1: alternate the flicks, starting on the right. Leave the long notes
# to the opposite hand.
for m, x in ((1.375, 8), (1.875, 5)):
    e.line(m, x, m+0.25, x)
# 9, 23 and 32: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((9, 0, 4), (9.25, 11, 8), (23, 0, 4), (32, 11, 8)):
    e.line(m, x, m+0.1875, y)
# 12, 29 and 30: carry the right-hand flicks to the next taps while the
# left hand takes the offbeats.
for m, x, y in ((12, 11, 8), (29.875, 8, 12), (30.375, 9, 8)):
    e.line(m, x, m+0.25, y)
# 29, 40 and 58: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((29, 0, 0), (29, 11, 11), (40, 3, 0), (40, 8, 11), (58.25, 3, 0), (58.25, 8, 11)):
    e.line(m, x, m+0.25, y)
# 40 and 58: hold both slide releases through the rest. Only the side
# with a new hit needs to land.
for m, x, y in ((40.375, 0, None), (40.375, 8, 11), (58.625, 0, None), (58.625, 8, 8)):
    e.line(m, x, m+0.25, y)
save(e, 508, 30)
