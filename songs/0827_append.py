"""まるで二重振り子のセカイ！ APPEND"""
from song import *
e = start()


def gone(m, key):
    """Take the FLK on key at m away."""
    e.c.notes.remove(e.note(m, key, ('FLK',)))


def ring(m, key, m2, air=''):
    """The hand that strikes key at m rests there until m2. Over three eighths
    or more there is a step on every trace that PJSK has across the field."""
    n = e.note(m, key, ('TAP', 'CHR'))
    e.c.notes.remove(n)
    if m2 - m < .375: e.hold(m, m2, n.cell, n.width, ex=n.kind == 'CHR', air=air)
    else: e.slide(*((m + i/8, n.cell, n.width) for i in range(round((m2 - m) * 8) + 1)), ex=n.kind == 'CHR', air=air)


# m5.9, 149. Both hands hold an edge and the thumbs run up to the right twice.
# The first trace of the second run touches the strip: it is a step of the run,
# not of the strip.
for m in (5.875, 149):
    left, right = e.long(m, 1), e.long(m, 12)
    left.points = [(t, 0, w, v) for t, x, w, v in right.points]
    e.add('FLK', m + .375, 4, 3)
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m) < n.tick < e.t(m + .6): n.flick = 'R'

# m13-18. The free hand flicks up off the strip on every wide end of it.
# m28. And beside the chords.
for m, key in ((13.25, 5), (14.25, 10), (15.25, 2), (16.25, 10), (17.25, 2), (18.25, 10), (28.25, 12)):
    e.note(m, key, ('FLK',)).air = 'AIR'

# A gold key and a trace with a flick up on the same place: one gold key with a lift.
# m80-81. The gold keys are over the whole field, and only the half that is
# flicked is here: the other hand is on its way through the taps, 0.07 s apart.
for m, x, w in ((21.75, 1, 3), (25.75, 1, 3), (76.75, 5, 11), (77, 9, 7), (77.25, 9, 7), (77.5, 5, 11),
                (79.75, 0, 8), (80, 0, 8), (80.25, 0, 8), (80.75, 8, 8), (81, 8, 8), (81.25, 8, 8)):
    e.clear(m - .003, m + .003, keys=(0, 16) if m > 79 else (x, x + w))
    e.add('CHR', m, x, w, air='AIR')

# Flicks a quarter apart on one side, with nothing between them for that hand.
for m, key, air in ((45.125, 1, 'AUL'), (45.375, 1, 'AUL'), (53.125, 13, 'AUR'), (53.375, 13, 'AUR'), (82.75, 8, 'AUL'),
                    (83, 8, 'AUR'), (83.25, 8, 'AUL'), (129.125, 5, 'AIR'), (129.25, 13, 'AIR'), (129.375, 8, 'AIR')):
    e.air(m, key, air)

# m29-35. Six short holds one after the other under one hand, each caught by
# the finger that is there: two flights of three. The hand strikes at the foot of each.
for m, cells in ((29.125, ((8, 3), (11, 2), (13, 3))), (30.75, ((5, 3), (3, 2), (0, 3))),
                 (32.625, ((8, 3), (11, 2), (13, 3))), (34.25, ((5, 3), (3, 2), (0, 3)))):
    for k in (m, m + .375):
        for i, (x, w) in enumerate(cells): e.drop(k + i/8, x)
        points = [(k, *cells[0])]
        for i in (1, 2): points += [(k + i/8 - 1/192, *cells[i - 1], False), (k + i/8, *cells[i])]
        e.slide(*points, (k + .375, *cells[2]), ex=True)

# m41.75, 111.125. The short hold ends as both hands strike beside it: no lift.
for m in (41.75, 111.125): gone(m, 8)

# m45.6, 133. The right hand runs from its gold key into the strip.
for m in (45.625, 133): e.carry(m, 12, (m + 1/64, 8, 7), (m + 1/32, 5, 8))

# m58.75-62.9. One strip narrows for four measures. The steps are where its
# edges meet the keys, so that they stay straight.
e.drop(58.75, 8)
e.slide((58.75, 0, 16), (59.125, 1, 14), (59.875, 2, 12), (61, 4, 8), (61.75, 5, 6), (62.875, 7, 2))
gone(62.875, 10)
# m63-67.75. Traces over the whole field every eighth, cut out where a key is
# struck: one hand rests while the other one plays. Each key rings on under its
# hand until that hand has to go.
e.c.notes = [n for n in e.c.notes if not (n.kind == 'FLK' and e.t(63) < n.tick <= e.t(67.75))]
e.long(63.25, 13).points.append((e.t(64.125), 12, 4, True))
a = e.long(64.375, 1)
a.points = [(e.t(64.375 + i/8), 0, 4, True) for i in range(9)]
for m, key, m2, air in ((65.5, 12, 65.875, ''), (65.875, 1, 66, ''), (66.0625, 5, 66.375, ''), (66.375, 10, 66.5, ''),
                        (66.5, 4, 66.625, ''), (66.625, 12, 67.75, 'AIR'), (67, 7, 67.25, ''), (67.375, 2, 67.75, 'AIR')):
    ring(m, key, m2, air)

# m85-90. The hand slides on from its last tap, as in the MASTER.
e.carry(85.4271, 9, (85.4896, 11, 5), (85.5521, 13, 3), (85.6146, 12, 4))
e.carry(87.7188, 2, (87.7812, 0, 4), (87.8698, 0, 3), (87.9427, 0, 4))
e.carry(88.8281, 13, (88.9141, 11, 4))
e.carry(90.2734, 13, (90.3724, 12, 4), (90.4688, 11, 4), (90.5677, 8, 5), (90.6146, 5, 6), (90.6667, 3, 4))
# m98.9. The finger in the middle stays there from the fir tree to the next gold pair.
e.carry(98.875, 7, (98.9375, 7, 2))

# m105.9, 107.5. The other hand strikes the strip anew and takes it to its side.
for m, x, w in ((105.875, 8, 5), (107.5, 3, 5)):
    b = [l for l in e.c.longs if l.tick == e.t(m)][0]
    b.points[:1] = [(b.tick, x, w, True), (b.tick + 2, *b.points[0][1:3], False)]

# m152. The pendulum: every swing goes to the right.
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(152) < n.tick < e.t(153.1): n.flick = 'R'
for x in (1, 13):
    a = e.long(154.125, x, end=True)
    a.points[-1] = (*a.points[-1][:3], True)

# A tap or a gold key right on the head of a strip is that head.
for l in e.c.longs:
    for n in [n for n in e.c.notes if n.kind in ('TAP', 'CHR') and not n.air and (n.tick, n.cell, n.width) == l.points[0][:3]]:
        e.c.notes.remove(n)
        l.ex = l.ex or n.kind == 'CHR'
e.ground()
e.flow()

# 65: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(65.125, 11, 65.5, 11)

# 57: the two inward brushes reach the inner keys of the next chord.
# Mark only that side of each pair.
for m, x in ((57.125, 7), (57.625, 5)): e.kind(m, x, 'CHR')
save(e, 827, 37)
