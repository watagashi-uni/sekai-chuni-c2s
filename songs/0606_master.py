"""スーサイドパレヱド MASTER"""
from song import *
e = start()
# m6 and 79: a tap steps out and back on a guide, then
# stays on the same keys through a short headless hold.
for m, x, edge in ((6.5, 8, 12), (79.5, 4, 0)):
    e.cut(m, x)
    e.cut(m+1/16, edge)
    l = e.long(m+1/8, x)
    l.kind = 'SLD'
    l.points[:0] = [(e.t(m), x, 4, True), (e.t(m+1/16), edge, 4, True)]

# m9-11: one tap, then 32 plain traces. Both positions cover
# keys 12-14. Keep the small reversals as sixteenth steps on
# one strip so the right hand can stay down while the left lifts.
e.cut(9, 13)
assert e.clear(9, 11 + 1/384, ('FLK',), keys=(11, 16)) == 32
e.slide(*((9 + i/16, 12 - i % 2, 4) for i in range(33)))

# m13-14: each tap leads to one up trace, with the left
# hand busy on the shaking strip. Carry right along the
# guide and lift at its tip, then return for the next tap.
for m, x, w, y, v in ((13, 8, 8, 5, 6), (13.5, 5, 6, 11, 5),
                       (14, 11, 5, 5, 6), (14.5, 5, 6, 11, 5)):
    e.cut(m, x)
    e.cut(m+.25, y)
    e.slide((m, x, w), (m+.25, y, v), air='AIR')

# m25-37, 61 and 65: the taps each reach a headless hold
# through two traces in 53 ms. Preserve each tap, path, short
# stationary part and release, with no fresh hit in between.
for bar, start, mid, end in ((25, 5, 3, 0), (29, 0, 3, 5), (33, 5, 8, 11),
                             (37, 11, 8, 5), (61, 11, 8, 5), (65, 0, 3, 5)):
    m = bar+.5
    n = e.note(m, start)
    e.cut(m, start)
    e.cut(m+1/64, mid)
    l = e.long(m+1/32, end)
    l.kind = 'SLD'
    l.points[:0] = [(n.tick, start, n.width, True), (n.tick+6, mid, 5, False)]

# m29 and 37: the zero-length hit is the shared head of both
# diverging arcs. Put the second branch on gold.
for m in (29.875, 37.875):
    e.cut(m, 7)
    for l in e.c.longs:
        if l.tick == e.t(m) and l.points[-1][1] == 11:
            l.ex = True

# m42 and 44: the inward swipe meets a real gold slide head.
for m, key, direction in ((42, 9, 'L'), (44, 4, 'R')):
    e.note(m+7/32, key).flick = direction
    e.long(m+.25, 7).ex = True

# 5, 7 and 78: hold both lifts through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((5.875, 4, None), (5.875, 8, 12), (7.875, 4, None), (7.875, 8, 8), (78.875, 4, 0),
                (78.875, 8, None)):
    e.line(m, x, m+0.25, y)
# 9, 10 and 13: sustain the slide releases over the long notes on the
# other side. Land on the next hit for that hand.
for m, x in ((9.75, 0), (10.75, 0), (13.75, 11)):
    e.line(m, x, m+0.25, x)
# 17, 19 and 21: alternate the flicks over the rests, starting on the
# left.
for m, x, y in ((17.125, 4, 5), (19.125, 8, 7), (21.125, 4, 5)):
    e.line(m, x, m+0.25, y)
# 30 and 38: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((30.75, 11), (38.75, 0)):
    e.line(m, x, m+0.25, x)
# 51: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(51, 8, 51.25, 11)
# 63: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(63.875, 0, 64.125, 0)
save(e, 606, 31)
