"""テレキャスタービーボーイ APPEND"""
from song import *
e = start()
pjsk = load_pjsk(sys.argv[1])
# 0.75-0.875: the TAP's slide (kept) is the stem of a little figure PJSK draws round it with long notes
# nobody judges: a loop and a stroke meeting at its foot, two thin bars across its top. Each is shorter
# than 0.06 s, so the draft drops them as flashes. Drawn in black trails along their middles, as the
# game's charts draw on a held note; nothing to strike.
deco = [l for l in pjsk.longs if l.kind != 'GUIDE' and l.tick < e.t(1) and not l.head and not l.end
        and e.c.seconds(l.last) - e.c.seconds(l.tick) < 0.1]
mid = lambda l, t: sum(l.at(t)) - l.at(t)[1] / 2
for l in deco:
    a, *_, b = l.points
    if a[1:3] == b[1:3]: e.draw(((a[0] + b[0]) / 2 / 384, a[1] + 2 / 3), ((a[0] + b[0]) / 2 / 384, a[1] + a[2] - 2 / 3), color='BLK')
    else: e.draw(*((t / 384, mid(l, t)) for t in sorted({*range(a[0], b[0], 2), b[0]})), color='BLK')
assert len(deco) == 4
# 22: the mirror of 18 (both AIRs kept there): the left hand flicks up-left off the middle key (5-11) at 22,
# the right one up-right off 11-16 at 22.125. The draft puts a key whose middle is the field's middle in
# the right hand's row and drops its AIR as too close to 22.125: it is the other hand's.
e.air(22, 8, 'AUL')
# 23.75-24: three pairs flicked right 0.165 s apart, nothing else struck: the hands take them in turn
# (0.33 s between one hand's AIRs). The draft, splitting the hands at the field's middle, left the middle
# pair without its AIR.
for key in (5, 9): e.air(23.875, key, 'AUR')
# 29.5-29.875, 30.5-30.875, 41.5-42.875, 58.5-58.875: pairs flicked by one hand every 3/16 beat (0.247 s)
# while the other taps between them, and 34.5-34.875, 59.5-59.875 both hands flicking outwards as often:
# AIRs closer than 0.25 s for one hand, the draft keeps the last (59.6875 keeps PJSK's middle flick up).
# 33, 58: a critical tap flicked right then three critical traces 1/64 apart onward to the edge (and the
# mirror at .25): one swipe; the tap's AUR and three FLKs, as drafted (too few for a sweep SLIDE).
# 11-11.375: a slide from the left edge widening right under the other hand's taps (check.py's note at
# 11.125): PJSK's own; the hand on it strikes them.
# 15-16.375: four slides one a beat close in to the middle and fan out into six, two of them with no head
# in PJSK (ExTAPs where the hands already hold): PJSK's own (check.py's notes on long notes at 16).
# 36.75 and 61.75: the three leftward runs cross the whole slider in
# 82 ms. Strike each outside tap once, then sweep through four flicks.
e.swipe(36.75, 13, 'L', head='TAP')
for m in (61.75, 61.875): e.swipe(m, 13, 'L', head='CHR')

# 9: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(9, 11, 9.25, 8)
# 9 and 13: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((9.375, 4), (13.375, 8)):
    e.line(m, x, m+0.25, x)
# 20: carry the right flick inwards to the next tap.
e.line(20.375, 12, 20.625, 8)

# 36.875 and 62: the left sweep crosses the next centre tap before
# reaching the wall. Keep the return strike clear.
for m, x in ((36.875, 5), (62, 4)): e.kind(m, x, 'CHR')

# 0.75: the middle tap starts the left edge of the silent
# curve. Keep the wide hit and the little loop drawn over it.
e.taper(.75, 5)
save(e, 134, 31)
