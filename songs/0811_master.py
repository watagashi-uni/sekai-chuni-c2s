"""ヘレディティ MASTER"""
from song import *
from draft import span, trail
e = start()

# 4, 6 and 14: the moving tip ends on the returning tap 74 ms later.
for m in (4.625, 6.625):
    e.kind(m, 12, 'CHR')

e.kind(14.625, 5, 'CHR')

# 7: the wide gold strikes include the upward flick. Keep the
# flashing guides unjudged, alternating hands to touch the far
# trace while the striking hand lifts.
e.clear(7, 7.7)
for m, x, w in ((7, 0, 8), (7.25, 9, 7), (7.5, 0, 5)):
    e.drop(m, x)
    g = next(l for l in e.source.longs if l.tick == e.t(m) and not l.head)
    e.c.crushes.extend(trail(g))
    e.add('CHR', m, x, w, air='AIR')
    e.add('CHR', m+.125, 16-x-w, w)

# 10: keep the approaching stroke on the left until the right
# tap, then let the right trace return beside the next left tap.
e.clear(10.25, 10.51, ('FLK',))
e.cut(10.25, 0)
e.cut(10.375, 13)
e.glide(4, (10.25, 0), (10+7/24, 3), (10+1/3, 5), (10.375, 8), ex=True)
e.glide(4, (10.375, 12), (10+5/12, 9), (10+11/24, 7), (10.5, 4), ex=True)
e.kind(10.5, 2, 'CHR')

# 0, 11-15, 27, 49, 57 and 64-65: alternate the neighbouring
# strikes with the opposite hand to retain the real side lifts.
for m, x, side in ((.875, 1, 'L'), (11.75, 5, 'L'), (11.875, 3, 'L'),
                   (14.75, 5, 'R'), (14.875, 7, 'R'), (27.5, 11, ''),
                   (27.75, 0, ''), (27.875, 0, ''), (64.875, 5, 'R'),
                   (65, 11, '')):
    e.note(m, x).air = 'AU'+side if side else 'AIR'
for m, x, side in ((49, 12, 'AUR'), (57, 2, 'AUL')):
    e.long(m, x).air = side
    for d in (.25, .375):
        e.note(m+d, x).air = side

# 16, 18 and 20: two paths cross, one at speed and one through
# the closing reversal. Stay down at the outside during the gap.
# The second curve has no fresh attack at the intersection.
e.c.lines.clear()
for m in (16, 18, 20):
    left = m != 18
    a = e.long(m+.25, 8)
    b = e.long(m+.5, 13 if left else 1)
    c = e.long(m+258/384, 1 if left else 13)
    d = e.long(m+261/384, 8)
    e.clear(m+.5, m+.8)
    a.points.extend([(e.t(m)+195, 3 if left else 8, 5, False),
                     (e.t(m)+198, 0 if left else 11, 5, True)])
    a.points.extend(c.points)
    b.points[-1] = (b.last, 6, 4, True)
    b.points.extend(d.points[1:])
    b.air = d.air
    e.c.longs.remove(c)
    e.c.longs.remove(d)

# 36: the last trace in each short run still sits under the hand.
for m, x in ((36.3125, 1), (36.8125, 12)):
    e.cut(m+.125, x)
    l = e.long(m, x)
    l.points[-1] = (e.t(m+.125), x, 3, True)

# 48 and 56: carry the outside strikes into their trace-headed
# slides through the brief sweep, including the intermediate tile.
for m, x in ((48.25, 5), (48.75, 11), (56.25, 7), (56.75, 0)):
    n = e.note(m, x)
    e.c.notes.remove(n)
    g = next(g for g in e.source.notes if g.trace and g.tick == e.t(m)+3)
    l = next(l for l in e.c.longs if l.tick == e.t(m)+6)
    l.points[:0] = [(n.tick, n.cell, n.width, True), (g.tick, *span(g.cell, g.width), False)]
    l.ex = n.kind == 'CHR'

# 51, 54 and 59: the centre remains occupied. Use the free side
# of each independent gold hit, retaining the fast outward flicks.
for m, x in ((51.25, 4), (54.25, 4), (54.5, 8), (54.75, 4), (59.25, 8)):
    n = e.note(m, 8)
    n.cell, n.width = x, 4

# 67: both hands approach from the outside, then split on the
# central trace. Preserve both arms without two extra starts.
e.clear(67.25, 67.5)
for l in e.c.longs:
    if l.tick == e.t(67.25)+3:
        left = l.points[-1][1] < 8
        l.points[:1] = [(e.t(67.25), 0 if left else 12, 4, True),
                        (e.t(67.25)+3, 3 if left else 9, 4, False),
                        (e.t(67.25)+6, 5 if left else 8, 3, True)]

# 4 and 5: alternate the flicks, starting on the right. Leave the long
# notes to the opposite hand.
for m, x in ((4.8125, 11), (5.8125, 0)):
    e.line(m, x, m+0.1875, x)
# 9, 13 and 44: carry the right flicks across the gaps to the next
# hits.
for m, x, y in ((9.25, 12, 8), (13.25, 12, 8), (44.375, 13, 13)):
    e.line(m, x, m+0.25, y)
# 21: bring both hands in from the outer flicks to the narrower chord.
e.line(21.25, 0, 21.5, 3)
e.line(21.25, 11, 21.5, 9)
# 26, 52 and 53: carry the right-hand flicks to the next taps while the
# left hand takes the offbeats.
for m, x, y in ((26, 11, 11), (52.5, 11, 12), (53, 11, 12), (53.5, 11, 11)):
    e.line(m, x, m+0.25, y)
# 30: carry the left flick inwards to the next tap.
e.line(30, 0, 30+5/24, 4)
# 30: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(30.5, 11, 30+5/6, 8)
# 45: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(45.875, 0, 46.125, 3)
save(e, 811, 30)
