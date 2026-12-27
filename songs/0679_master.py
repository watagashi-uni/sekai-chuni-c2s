"""CRASH THE PARTY MASTER"""
from song import *
e = start()
# 5 and 9: the first of the ups on every half measure is a trace
# over the crossing curve. The curve brushes it on its way; the
# free hand lifts there as it does at 6.5, 7.5, 8.5 and 10.5.
e.note(5.5, 8).flick = 'L'
e.air(5.5, 8)
e.air(9.5, 8)

# 8, 12, 48 and 52: both hands are flung out of the two tails, two
# traces a hand in 23 ms. The one still on the tail is passed by
# holding it. At 48 both hands go right and at 52 both go left.
for m, ks in ((8, (4, 11)), (12, (4, 11)), (48, (4, 10)), (52, (5, 11))):
    for k in ks:
        e.cut(m+1/128, k)
e.note(48+1/64, 7).flick = 'R'
e.note(52+1/64, 9).flick = 'L'

# 15-16: the slide leaps over the field at its half beat on a guide
# into a trace head. The hand never leaves, so it is one slide.
for m, x, y in ((15.5, 8, 0), (16.5, 0, 8)):
    arm, rest = e.long(m, x, end=True), e.long(m+1/64, y)
    e.c.longs.remove(rest)
    arm.points += rest.points
    arm.air = rest.air

# 19-20: here the same leap comes off a tap, and at 53-54 it ends
# in a short hold; 61-66 fling a tap into the shaking strips.
# Each trace head is taken by the finger that struck the tap.
for m, x, y in ((19.5, 12, 5), (20.5, 0, 10), (53.5, 13, 8), (54.5, 2, 8),
                (61, 6, 1), (63, 8, 13), (65, 6, 1), (66, 9, 13)):
    n = e.note(m, x)
    e.cut(m, x)
    arm = e.long(m+1/64, y)
    arm.kind, arm.ex = 'SLD', n.kind == 'CHR'
    arm.points.insert(0, (n.tick, n.cell, n.width, True))

# 24: a tap and four traces cross a third of the field in 93 ms.
# One stroke to the right brushes them all.
e.swipe(24.75, 1, 'R', head='TAP')

# 28: the crash closes to a point and then bursts to both sides.
# The left half gets the same three brushes as the right one.
e.drop(28.75, 6)
for i, (x, w) in enumerate(((3, 5), (1, 4), (0, 4))):
    e.add('FLK', 28.75+(i+1)/96, x, w, flick='L')

# 30, 32 and 34: brushes back across the field out of a tail. Only
# the trace clear of the tail needs a stroke.
for m, k, x, way in ((30.5, 11, 10, 'L'), (32.5, 3, 5, 'R'), (34.5, 4, 6, 'R')):
    e.cut(m+1/128, k)
    e.note(m+1/64, x).flick = way

# 36 and 69-74: the brush off the tap runs towards the middle.
for m, x, way in ((36.5, 6, 'R'), (69.75, 7, 'R'), (70.75, 8, 'L'), (73.75, 8, 'L'), (74.75, 7, 'R')):
    e.note(m+1/64, x).flick = way

# 41-43: four traces in 31 ms from the tap at the edge. One brush
# where the sweep arrives, the way it moves.
for m, x, y, way in ((41.5, 11, 8, 'L'), (42, 4, 8, 'R')):
    e.cut(m+1/64, x)
    e.note(m+1/48, y).flick = way
e.cut(43.25+1/64, 12)
e.cut(43.75+1/64, 3)

# 43-45: one hand comes in at 43 and stays in the middle to the end
# of the shaking, across two trace heads. The other one sweeps over
# it, and is up between its strikes on the two edges.
arm, hold, shake = e.long(43, 13), e.long(43.2604, 8), e.long(43.7604, 8)
for l in (hold, shake): e.c.longs.remove(l)
arm.points += [(e.t(43.75), 5, 6, True)] + shake.points[1:]
arm.air = shake.air
e.line(43, 1, 43.25, 1)
e.line(43.5, 13, 43.75, 13)
e.line(44, 1, 45, 1)

# 45 and 49: the hand that rises at the bar comes down on the slide
# a beat later, over the start of its partner's curve.
e.line(45, 8, 45.25, 13)
e.line(49, 1, 49.25, 1)

# 56.25: both silent branches leave the first gold hit. The
# spirals open on opposite sides between steps. Give both a
# shared gold pickup, retaining their different paths.
for arm in e.c.longs:
    if arm.tick == e.t(56.25):
        arm.ex = True
# 57: the trace at the end of the spiral lies on both its tails.
e.cut(57, 9)

# 15-20: one hand holds the growing pillar. The other swings over
# it and is up from each flick to its next strike on that edge.
for m, x in ((15.75, 1), (16.75, 13), (19.25, 13), (19.75, 13), (20.25, 1), (20.75, 1)):
    e.line(m, x, m+.25, x)

# 4: keep the left hand up from the slide release to the next tap while
# the right follows the long note.
e.line(4.5, 0, 4.75, 4)
# 55 and 61: carry the right-hand slide releases to the next slides
# while the left hand takes the long notes.
for m, x, y in ((55.75, 12, 8), (61, 9, 12)):
    e.line(m, x, m+0.25, y)
# 65 and 66: alternate the slide releases, starting on the left. Leave
# the offbeats to the opposite hand.
for m, x, y in ((65.25, 0, 3), (66.25, 11, 8)):
    e.line(m, x, m+0.25, y)

# 28.5: the gold hit cuts into two jagged arms. Keep both
# sets of teeth after that shared wide attack.
e.taper(28.5, 7)
save(e, 679, 29)
