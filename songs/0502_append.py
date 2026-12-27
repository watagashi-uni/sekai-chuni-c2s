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
# 17, 73: both slides curve into an overlap. One palm can follow both,
# so keep their full curves and the change of width at the release.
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
# 90.5 and 91.5: close both hands, let the left one take the
# shared centre trace, then open again. Keep the right edge of
# that middle flick one cell short to separate the contacts.
for m in (90.5, 91.5):
    e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(m)]
    width = 4 if m == 90.5 else 5
    for x, way in ((8-width, 'R'), (8, 'L')):
        e.add('FLK', m+1/16, x, width, flick=way)
        e.add('FLK', m+3/16, x, width, flick='L' if way == 'R' else 'R')
    e.add('FLK', m+2/16, 5, 5, flick='R')
    for key, way in ((2, 'L'), (13, 'R')):
        n = e.note(m+.25, key)
        n.kind, n.flick = 'FLK', way
# 96, 97.5: a hit and a trace up on it, as one: the AIR is the hit's.
for m, key, cell, w in ((96, 4, 4, 12), (97.5, 0, 0, 16)):
    e.c.notes.remove(e.note(m, key, ('FLK',))); e.place(m, key + 2, cell, w); e.air(m, key + 2)

# 65.75: one gold hit and five traces move left in a tenth of
# a second. Flick straight across, then take the next full hit.
e.swipe(65.75, 13, 'L', head='CHR')

# 42: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x in ((42.25, 12), (42.75, 0)):
    e.line(m, x, m+0.5, x)
# 43: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(43.375, 0, 43.75, 0)
# 44 and 45: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((44.375, 12, 12), (44.75, 0, 4), (45.375, 0, 0)):
    e.line(m, x, m+0.375, y)
# 53: keep the right hand up from the flick to the next slide while the
# left takes the intervening tap.
e.line(53.75, 12, 54, 8)
# 56: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(56, 0, 56.25, 0)
# 57: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(57.25, 0, 57.5, 0)
e.line(57.25, 11, 57.5)

# 94-95: mirror the gold flick triples. Alternate left-right-left then
# right-left-right, leaving 324 ms between lifts of the same hand.
e.air(94.5, 3, 'AUR')
e.air(95.375, 8, 'AUR')
e.air(95.5, 0, 'AUL')
save(e, 502, 32)
