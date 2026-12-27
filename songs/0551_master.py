"""ロストアンブレラ MASTER"""
from song import *
e = start()
# 7 and 8: lift into the gold pickup. Both guides spread
# from that hit to the trace heads 55 ms later. Follow
# every wobble and turn in together on the traces at 11.5.
e.kind(7.75, 7, 'CHR')
e.line(7.75, 7, 8, 6)
e.clear(8, 8.03125)
e.clear(11.5, 11.625, ('FLK',))
for x, mid, k in ((5, 3, 0), (8, 9, 12)):
    l = e.long(8 + 1/32, k)
    l.points[:0] = [(e.t(8), x, 3, True), (e.t(8 + 1/64), mid, 4, False)]
    l.points.extend([(e.t(11.5 + 1/64), mid, 4, False),
                     (e.t(11.5 + 1/32), x, 3, True)])
    l.ex = True

# 20-25, 40 and 55-60: the headless holds and the left
# branch at 40 already have gold taps as pickups. Use one
# gold head for each, with all the durations, alternating
# lifts and changing widths intact.
for g in e.source.longs:
    m = g.tick/384
    if g.head or g.kind == 'GUIDE': continue
    if 20 <= m < 26 or m == 40 or 55 <= m < 61:
        k = round(g.points[0][1])
        e.cut(m, k)
        e.long(m, k).ex = True

# 35 and 50: land on the real hits across the breaks.
# The original three flashes at 35 stay on the full strip.
e.line(35.75, 7, 36, 12)
e.kind(50.6875, 7, 'CHR')
e.line(50.6875, 7, 51, 1)
# 43: the inside fingers can stay on keys 5 and 10 through
# both traces. End on separate halves of the single wide trace
# so they do not have to rub against each other in the middle.
e.clear(43, 43.0625)
for x, mid, y in ((0, 3, 4), (9, 8, 8)):
    e.slide((43, x, 7), (43 + 1/64, mid, 5, False), (43 + 1/32, y, 4), ex=True)
# 62: keep both outward pairs before the full-width lift.
# At 64.375 the two guides vanish into the scroll jump
# immediately after the gold hit, with no more judgements.
e.air(62.75, 1, 'AUL')
e.air(62.75, 12, 'AUR')
e.air(62.875, 12, 'AUR')

# 12 and 14: carry the right-hand flicks to the next holds while the
# left hand takes the offbeats.
for m in (12.6875, 14.6875):
    e.line(m, 8, m+0.1875, 12)
# 41: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(41.75, 0, 41.9375, 4)
# 43 and 44: carry the right-hand flicks to the next taps while the
# left hand takes the offbeats.
for m in (43.375, 44.375):
    e.line(m, 11, m+0.25, 11)
save(e, 551, 30)
