"""BOSS MASTER"""
from song import *
e = start()


def head(b, x, w, gold=False):
    """Strike x+w, the keys the other hand is not on. The strip has its whole width two ticks later."""
    t, *was = b.points[0][:3]
    rest = [q for q in b.points[1:] if q[0] > t + 2 or q[3]]
    if len(rest) + 1 < len(b.points): was = b.at(t + 2)
    b.points = [(t, x, w, True), (t + 2, *was, False), *rest]
    b.ex = b.ex or gold


def tip(a, x, w, air='AIR'):
    """Lift off x+w: the strip has its own shape until two ticks before the end."""
    t, *was = a.points[-1][:3]
    if was != [x, w]: a.points[-1:] = [(t, x, w, True)]
    if was != [x, w] and a.points[-2][0] < t - 2: a.points.insert(-1, (t - 2, *was, False))
    a.air = air


def pair(m, key):
    """The strip that ends on key at m, and the one that starts at m."""
    a = e.long(m, key, end=True)
    b, = [l for l in e.c.longs if l is not a and l.kind == 'SLD' and abs(l.tick - e.t(m)) <= 2]
    return a, b


# m5, 7. The wide trace at the half bar is the other hand's tip. The narrow
# hold beside it has no step of its own.
for m in (5.375, 7.375):
    l = e.long(m, 7)
    l.kind, l.points = 'HLD', [l.points[0], l.points[-1]]

# m11. Two taps draw in towards the right on two traces each, 0.13 s apart.
# The hand stays down and narrows with them.
for m, steps in ((11.25, ((9, 7), (9, 6), (11, 2))), (11.5, ((7, 8), (8, 5), (9, 3)))):
    e.cut(m, 10)
    e.clear(m, m + .2, ('FLK',))
    e.slide(*((m + i/12, *s) for i, s in enumerate(steps)), ex=m == 11.25)

# m18, 20, 22. One hand is flicked away and has nothing to do until the gold
# key on its own side. Its partner swings across underneath and back.
for m, x, end, y in ((18, 0, 18.5, 0), (20, 8, 20.375, 8), (22, 11, 22.5, 8)):
    e.line(m, x, end, y)

# m33-63. PJSK strikes a new, mostly full-width head on every accent, and the
# hands change places on it. Joined up they were a single strip for bars on end.
# Where the critical trace flicks up over the old tip, that hand lifts off
# with it: the tip opens to the keys of the flick, as PJSK does itself at
# m41.75 and 50.25. The other hand strikes the rest of the field.
for m, key, up, new in (
        (42, 9, (9, 3), (0, 9)), (45.25, 4, (0, 8), (8, 8)), (45.5, 12, (8, 8), (0, 8)),
        (45.75, 1, (0, 8), (8, 8)), (46, 9, (9, 3), (0, 9)), (47.75, 4, (0, 8), (8, 8)),
        (50, 11, (11, 2), (0, 11)), (50.5, 11, (5, 11), (0, 5)), (51.75, 1, (0, 11), (11, 5)),
        (53.25, 4, (0, 11), (11, 5)), (53.5, 12, (5, 11), (0, 5)), (53.75, 1, (0, 11), (11, 5)),
        (54, 9, (9, 3), (0, 9)), (55.75, 4, (0, 11), (11, 5)), (59.25, 12, (5, 11), (0, 5)),
        (59.5, 1, (0, 11), (11, 5)), (63.25, 1, (0, 11), (11, 5)), (63.5, 12, (5, 11), (0, 5))):
    a, b = pair(m, key)
    e.c.notes.remove(e.note(m, up[0], ('FLK',)))
    tip(a, *up)
    head(b, *new)

# No flick: the old tip just ends and the new head takes the keys beside it.
# m57.6875 and 61.6875 are the same hand again, a real second strike.
for m, key, *new in (
        (33.75, 8, 0, 8), (33.875, 3, 8, 8), (34, 8, 0, 8), (35.75, 3, 8, 8), (35.875, 8, 0, 8),
        (37.125, 3, 5, 11), (37.625, 0, 4, 8), (37.875, 4, 8, 8), (38, 12, 0, 12), (38.75, 3, 5, 11),
        (38.875, 9, 0, 9), (42.375, 4, 7, 9), (42.75, 9, 0, 9), (46.375, 1, 4, 12), (46.75, 12, 0, 12),
        (52.875, 12, 0, 12), (54.375, 1, 4, 12), (54.6875, 12, 0, 12), (56.6875, 1, 4, 12),
        (57.6875, 1, 4, 9), (57.875, 1, 4, 12), (58, 12, 0, 12), (58.25, 1, 4, 12), (58.6875, 12, 0, 12),
        (60.6875, 12, 0, 12), (61.6875, 12, 3, 9), (61.875, 12, 0, 12), (62, 1, 4, 12), (62.25, 12, 0, 12),
        (62.6875, 1, 4, 12), (63.6875, 1, 4, 12)):
    head(pair(m, key)[1], *new)

# The critical tap is the head of the unjudged strip under it.
for m, key, tap, *new in (
        (26, 12, 0, 0, 12), (37.75, 8, 4, 4, 4), (43.75, 1, 0, 4, 12), (44.75, 12, 1, 1, 8),
        (49.875, 3, 0, 5, 11), (50.875, 3, 0, 5, 11), (56.875, 12, 3, 3, 9), (58.875, 1, 3, 4, 9),
        (60.875, 1, 3, 4, 9), (62.875, 12, 3, 3, 9)):
    a, b = pair(m, key)
    e.c.notes.remove(e.note(m, tap, ('CHR',)))
    head(b, *new, gold=True)

# Here the flick is on the other side from the old tip, and the new strip goes
# back to where it was. That hand stays down and opens with the accent. The
# free one has both PJSK's strike and its flick: a gold key with a lift.
e.cut(49, 0)
for m, x in ((47.25, 8), (47.5, 8), (49, 0), (55.25, 5), (55.5, 5), (57, 5), (57.25, 5), (57.5, 5),
             (58.5, 0), (59, 0), (61, 0), (61.25, 0), (61.5, 0), (62.5, 5), (63, 5)):
    n = e.note(m, x, ('FLK',))
    n.kind, n.flick, n.air = 'CHR', '', 'AIR'

# m39. Only traces from the first gold key to the second: the finger runs out
# to the right, waits and runs back into the strip without leaving the floor.
e.clear(39, 39.03)
e.clear(39.12, 39.15)
e.drop(39.03125, 12)
arm = e.long(39.15625, 7)
arm.points[:0] = [(e.t(39 + i/384), x, w, i != 54) for i, x, w in ((0, 7, 2), (6, 9, 3), (12, 12, 3), (48, 12, 3), (54, 9, 3))]
arm.ex = True

# m48. The right hand flicks out of the full width three times. The left one
# takes the shaking strip.
a, b = pair(48, 0)
tip(a, 8, 8, 'AUR')
b.ex = True

# m63.875. Right stays on its strip, left strikes. Both open and lift on the last beat.
e.cut(64, 0)
e.cut(63.875, 0)
left, right = sorted((l for l in e.c.longs if l.last == e.t(64)), key=lambda l: l.at(e.t(63.9375))[0])
head(left, 0, 12, gold=True)
right.points[0] = (right.tick, 12, 3, True)
tip(left, 0, 8)
tip(right, 8, 8)

# 32: the full-width slide lifts into a pair. Both landing
# taps belong to that single wide return. The centre up then
# comes back on the same two keys as the left taper releases.
e.line(32, 0, 32.25)
for x in (3, 9): e.kind(32.25, x, 'CHR')
e.line(32.5, 7, 32.75, 7)
save(e, 856, 30)
