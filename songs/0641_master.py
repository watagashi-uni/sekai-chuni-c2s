"""君が飛び降りるのならば MASTER"""
from song import *
e = start()
# 20.5: both up flicks have a clear half measure before the pair of
# outward landings. Carry the hands apart through that rest.
for k in (4, 11): e.line(20.5, k, 21, k)

# 45-50: every gold attack already starts one of the headless
# vibrating strips. Strike only once and retain all the tiny turns.
for m, k in ((45.75, 7), (46.75, 7), (47.75, 1), (49.75, 7), (50.75, 7)):
    e.cut(m, k)
    e.long(m, k).ex = True

# 57, 63, 65, 67: the moving hand takes over at the centre and the
# other hand lifts off the exposed side of the up trace. Put the real
# attacks at 66 and 67.5 beside their steps too, away from held fingers.
for m, x in ((57, 3), (63, 3), (65, 11), (67, 11)):
    e.cut(m, 7)
    e.add('CHR', m, x, 2, air='AIR')
for m in (66, 67.5): e.place(m, 7, 3, 2)

# 77-81: from the outer gold tap the hand sweeps inwards, opposite
# the direction of the neighbouring air. Keep each quick swipe.
for n in e.c.notes:
    if e.t(77) <= n.tick < e.t(82) and n.kind == 'FLK':
        n.flick = 'L' if n.cell == 7 else 'R'

# 99: protect the repeat 71 ms after the shaking tip. At 101 the two
# simultaneous side flicks cover the full-width trace as they rise.
e.kind(99.3125, 1, 'CHR')
e.clear(101, 101.125, ('FLK',))

# 22, 28 and 30: sustain the flicks over the ground notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((22.25, 0, 4), (28.25, 11, 12), (30.25, 11, 8)):
    e.line(m, x, m+0.375, y)
# 33: alternate the flicks, starting on the left. Leave the long notes
# to the opposite hand.
for m, x in ((33.25, 0), (33.75, 11)):
    e.line(m, x, m+0.25, x)
# 47 and 51: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((47, 12, 11), (51, 0, 0)):
    e.line(m, x, m+0.25, y)
# 53, 55 and 59: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((53, 11, 12), (55, 11, 12), (59, 0, 0)):
    e.line(m, x, m+0.375, y)
# 92: hold both flicks up to the next chord.
e.line(92, 0, 92.25, 3)
e.line(92, 8, 92.25, 9)
# 96: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(96.75, 8, 97, 8)
save(e, 641, 30)
