"""千本桜 APPEND"""
from song import *
e = start()
def calm(m, key, a, b):
    """The edges of the long note at (m, key) shake between a and b, an effect: it goes straight there."""
    l = e.long(m, key); l.points = [q for q in l.points if q[3] or not e.t(a) < q[0] < e.t(b)]
# 12.5, 76.5: two broad slides that change sides six times in 0.4 s, an effect: a hold a hand.
for m in (12.5, 76.5):
    for key in (1, 14): l = e.long(m, key); l.kind, l.points = 'HLD', [l.points[0], l.points[-1]]
# 26.25: they meet in the middle, cross and are back within 6 ticks: in to the middle and out again.
for key, cell in ((1, 4), (14, 8)):
    l = e.long(26.25, key); l.points = [l.points[0], (e.t(26.375), cell, 4, True), l.points[-1]]
# 25.75, 49.75: critical traces 0.024 s after the notes beside them, along guides: the hand swipes on
for m, key, way in ((25.765625, 2, 'L'), (49.765625, 5, 'R'), (49.765625, 13, 'R')): n = e.note(m, key); n.kind, n.flick = 'FLK', way
# 43, 67: slides that start broad and narrow at once, with a frill on the way
for m, key in ((43, 6), (43.25, 4), (43.5, 14), (43.75, 1)): calm(m, key, m + 50/384, m + 89/384)
for m, key in ((67, 6), (67.25, 1), (67.25, 14), (67.5, 1), (67.5, 8), (67.5, 14), (67.75, 1), (67.75, 5), (67.75, 9), (67.75, 13)): calm(m, key, m + 25/384, m + 43/384)
# 50.25: the same as 26.25 with a pair a hand: the inner ones are held (the critical trace in the
# middle of them is their node), the outer ones beside them
for m, key in ((50.125, 9), (50.1875, 5)):
    l = e.long(m, key); l.points = [l.points[0], (e.t(50.375), *l.points[0][1:3], True), l.points[-1]]
for key in (1, 13): l = e.long(50.25, key); l.kind, l.points = 'HLD', [l.points[0], l.points[-1]]
e.cut(50.375, 8)
# 44.5: the flick over the whole width with lines that fly off it to both sides, then half a bar of nothing
e.split(44.5, 1); e.air(44.5, 1, 'AUL'); e.air(44.5, 13, 'AUR'); e.burst(44.5)
# 77.5: the last two slides open to the edges, toothed: straight
for key in (1, 14): calm(77.5, key, 77.5, 77.75)
save(e, 110, 31)
