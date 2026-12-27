"""Sympathy APPEND"""
from song import *
e = start()
# 28, 28.875, 43.875: an edge tap sweeps in over traces. Point the FLKs
# inwards and protect the middle hold reached 0.020 s after the right trace.
for m in (28.015625, 43.890625):
    e.note(m, 4, ('FLK',)).flick = 'R'
e.note(28.890625, 10, ('FLK',)).flick = 'L'
e.long(28.90625, 6).ex = True
# 32: four headless slides grow out of one critical tap. One yellow chord
# starts the fan. Keep each path and the two separate taps on the edges.
e.cut(32, 6)
fan = [l for l in e.c.longs if l.tick == e.t(32)]
assert len(fan) == 4
for l in fan:
    l.ex = True
# 39-40: keep the three shaking steps. The returning slide flicks right
# across two traces 0.020 s apart while the other hand holds the middle.
# Swipe through the FLKs on the floor, with no lift before them.
e.long(39.859375, 2, end=True).air = ''
# 56.75, 58.75: one hand flicks the critical tap while the other starts
# the headless slide on the same keys. Keep the lift and protect the start.
# 59.75: the critical trace starts a second branch on the held centre keys.
for m in (56.75, 58.75, 59.75):
    e.long(m, 8).ex = True
# 68.75: the two branches spring from one judged head. Keep their paths,
# with a yellow head on the unjudged branch so both start in one touch.
branch, = [l for l in e.c.longs if l.tick == e.t(68.75) and l.points[-1][1] == 13]
branch.ex = True

# 30: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(30.875, 9, 31.375, 12)
# 44: hold both flicks up to the next chord.
e.line(44.25, 4, 44.5, 0)
e.line(44.25, 8, 44.5, 7)
save(e, 605, 29)
