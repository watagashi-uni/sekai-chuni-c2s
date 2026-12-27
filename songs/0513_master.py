"""CH4NGE MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# 29-30: one hand stays on the centre while the other traces
# the outer arcs. Both have to start again on the two short
# chord figures that follow. The earlier arc ends in their
# path, so keep the four pickups gold and the final lifts paired.
for m, keys in ((30.25, (5, 11)), (30.5, (0, 5))):
    for key in keys: e.long(m, key).ex = True


def carry(first, *pieces):
    """One SLIDE of a tap or a long note and the pieces that the same
    finger runs into. Each old head is a visible step."""
    if isinstance(first, Note):
        e.c.notes.remove(first)
        first, note = Long('SLD', [(first.tick, first.cell, first.width, True)], ex=first.kind == 'CHR'), first
        e.c.longs.append(first)
    first.kind = 'SLD'
    for m, x in pieces:
        l = e.long(m, x)
        e.c.longs.remove(l)
        first.points += l.points
        first.air = l.air


# 7: each tap leads through two traces 0.03 s apart to the trace
# head of a strip that comes back. The finger stays on the floor.
e.clear(7, 7.45, ('FLK',))
carry(e.note(7, 12), (7+3/64, 8))
carry(e.note(7.1875, 0), (7+15/64, 4))
carry(e.note(7.375, 8), (7+27/64, 12))

# 8: five traces run one way past the other hand's exit, a swipe.
e.swipe(8.75, 12, 'L', head='TAP')

# 12, 46, 51 and 52: guides with traces join the taps, the held
# blocks and the last strips. Both hands stay down through them all.
for m in (12, 46, 51, 52): e.clear(m, m+.3, ('FLK',))
carry(e.long(11.8125, 5), (12+3/64, 4), (12+19/64, 0))
carry(e.note(12, 12), (12+3/64, 8), (12+19/64, 12))
carry(e.note(46, 0), (46+3/64, 4), (46+19/64, 0))
carry(e.long(45.8125, 7), (46+3/64, 8), (46+19/64, 12))
carry(e.note(51, 0), (51+3/64, 4), (51+15/64, 0))
carry(e.note(51, 12), (51+3/64, 8), (51+15/64, 12))
carry(e.note(52, 4), (52+3/64, 0), (52+15/64, 4))
carry(e.note(52, 8), (52+3/64, 12), (52+15/64, 8))

# 14 and 48: the same for the hand that goes over and back between
# three short blocks. The other one flicks outwards four times.
for m, x, y, z, way in ((14, 5, 0, 12, 'AUR'), (48, 7, 12, 1, 'AUL')):
    e.clear(m+.125, m+.4, ('FLK',))
    carry(e.long(m, x), (m+5/32, x), (m+9/32, y), (m+13/32, x))
    e.air(m+.25, z, way)

# 10, 22 and 44: the fans have no guide, but both hands sweep the
# same way: right and back left, in 44 left first. The first one
# out of a strip takes only the keys past its end.
for m, way in ((10.5, 'R'), (10.75, 'L'), (22.5, 'R'), (22.75, 'L'), (44.5, 'L'), (44.75, 'R')):
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m) < n.tick < e.t(m+1/16): n.flick = way
for m, x, y in ((10.5, 10, 11), (44.5, 4, 3), (60.5, 10, 11), (62.5, 4, 3)): e.place(m+1/48, x, y, 2)

# 31-32: the swing of the guide goes on in single traces.
e.note(31.75, 5).flick = 'L'

# 42: finish the rightward stroke at full width and lift
# there on the up trace, clear of the previous narrow tip.
n = e.note(42.75, 0)
n.kind, n.flick, n.air = 'FLK', 'R', 'AIR'

# 60 and 62: guides under the swipes that lead nowhere else.
e.c.crushes = [p for p in e.c.crushes if p.tick not in (e.t(60.5), e.t(62.5))]

# 59-62: the hand of each wide gold flick is up until its next
# entry a beat later, on alternate sides.
for m, x, y in ((59.25, 0, 0), (59.75, 9, 12), (60.25, 0, 0), (61.25, 9, 12), (61.75, 0, 0), (62.25, 9, 12)):
    e.line(m, x, m+.25, y)
    o = e.any(m+.25, y)[4]
    if isinstance(o, Long): o.ex = True

# 17, 18 and 19: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((17.375, 4, 0), (17.375, 8, 11), (18.375, 0, 3), (18.375, 12, 8), (19.375, 4, 0),
                (19.375, 8, 12), (19.625, 4, 0), (19.625, 8, 12)):
    e.line(m, x, m+0.125, y)
# 32: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(32.75, 0, 33, 0)
# 51, 52 and 53: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((51.375, 4, 0), (51.375, 8, 12), (52.375, 0, 4), (52.375, 12, 8), (53.375, 4, 0),
                (53.375, 8, 12), (53.625, 4, 0), (53.625, 8, 12)):
    e.line(m, x, m+0.125, y)
save(e, 513, 28)
