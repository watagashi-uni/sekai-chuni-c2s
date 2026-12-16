"""Help me, ERINNNNNN!! APPEND"""
from song import *
from draft import path
e = start()
def curve(*points, ease=(), air=''):
    """A SLIDE through PJSK's own places (measure, cell, width), bent as PJSK bends it (1 out, 2 in)."""
    e.c.longs.append(Long('SLD', path(Long('SLD', [(e.t(m), c, w, i in (0, len(points) - 1)) for i, (m, c, w) in enumerate(points)], ease=list(ease))), air=air))
# 10-11.5: six wide slides without heads, under critical taps, all run into the middle and stay there. A hand a
# side holds the middle from the first tap on, as wide as they grow to be, and plays the later taps at its edge.
for m, keys in ((10, (3, 12)), (10.5, (3, 12)), (11, (2, 14))):
    for key in keys: e.drop(m, key)
for key in (3, 12): e.cut(10, key)
left = ((10, 0), (10.0312, 1.6), (10.0625, 3), (10.0938, 4.2), (10.125, 5.2), (10.5, 5.2), (10.75, 4), (11, 4), (11.25, 2.67), (11.5, 3))
for right in (False, True): e.slide(*((m, 8 if right else x, 8 - x, m in (10, 11.5)) for m, x in left), ex=True)
# 17, 73: one hand has both slides. They end up half on each other: side by side, two halves of the same keys.
for m, key, cell, w, key2, cell2, w2 in ((17, 2, 4, 3, 6, 7, 4), (73, 10, 5, 4, 14, 9, 3)):
    for k, c, v in ((key, cell, w), (key2, cell2, w2)):
        l = e.long(m, k); t, a, b = l.points[0][:3]
        l.points = [(t, a, b, True), (t + 24, c, v, False), (l.last, c, v, True)]
# 29, 56-56.5, 82-85, 88-89.75, 96-96.75: slides that shake by half their width or from edge to edge,
# moving or crossing as they do: effects, kept as PJSK draws them.
# 29.375: no line for the way from one hold to the next: there are FLKs on it.
e.c.crushes = [z for z in e.c.crushes if z.tick != e.t(29.375)]
# 56.5: a slide that runs in under that one and stays there unjudged: it ends where it gets there, the
# left hand has to be back at 56.75.
l = e.long(56.5, 2); l.points = [q for q in l.points if q[0] < e.t(56.62)] + [(e.t(56.625), 11, 5, True)]
# 41: 1/32 of critical traces over the whole width -> one scrub of 1/16, left and right
e.clear(41, 41.76, ('CHR', 'FLK'))
for i in range(13): e.add('FLK', 41 + i / 16, 5 * (i % 2), 11)
# 90.5, 91.5: 1/32 of traces over the whole width, and critical ones between that close in and open again: the
# hands rub inwards and out with those, 1/16 (no AIR lines: the arms would cross).
for m in (90.5, 91.5):
    e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(m)]
    for i, keys in enumerate((((4, 4), (8, 4)), ((5, 6),), ((4, 4), (8, 4)))):
        for cell, w in keys: e.add('FLK', m + (i + 1) / 16, cell, w)
    for key, way in ((2, 'L'), (13, 'R')): n = e.note(m + .25, key); n.kind, n.flick = 'FLK', way
# 96, 97.5: a hit and a trace up on it, as one: the AIR is the hit's.
for m, key, cell, w in ((96, 4, 4, 12), (97.5, 0, 0, 16)):
    e.c.notes.remove(e.note(m, key, ('FLK',))); e.place(m, key + 2, cell, w); e.air(m, key + 2)
save(e, 502, 32)
