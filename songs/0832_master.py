"""アイラ MASTER"""
from song import *
from draft import span
e = start()
e.ground()
e.flow()

# m5-10, 53-60, 82-87. Pairs of short holds side by side, one hand each. A
# broad trace lies over the end of the first and the start of the second: the
# hand moves over without lifting. Two short holds as in PJSK, the second gold.
for l in e.source.longs:
    if l.kind == 'HLD' and not l.head and any(n.trace and n.tick == l.tick and n.width > l.points[0][2] for n in e.source.notes):
        e.long(l.tick/384, span(*l.points[0][1:3])[0]).ex = True

# m17. The hold on the right ends on an upward trace, with the slide on the
# left. Both hands go up over the rest to the next pair.
e.long(17, 13, end=True).air = 'AIR'
e.line(17, 0, 17.25, 7)
e.line(17, 13, 17.25, 12)

# m67.375. The left hand holds the beat, the right one swings out: PJSK's
# lift is there as at m43. The next centre tap is the other hand's.
e.air(67.375, 8, 'AUR')

# Both hands fly up together into a gap and come down on the next pair.
# m51.875 and 75.875 come down one after the other, a sixteenth apart.
for m, x, m2, y in ((51.875, 1, 52.125, 0), (51.875, 9, 52.1875, 12), (75.875, 11, 76.125, 12), (75.875, 0, 76.1875, 0),
                    (55.75, 0, 56, 1), (55.75, 11, 56, 11), (59.75, 0, 60, 3), (59.75, 11, 60, 9),
                    (83.75, 0, 84, 1), (83.75, 11, 84, 11), (80.5, 1, 81, 0), (80.5, 8, 81, 11)):
    e.line(m, x, m2, y)
for m, m2 in ((77.125, 77.5), (77.625, 78), (78.375, 78.625)):
    for x in (0, 12): e.line(m, x, m2, x)
# m89. Nothing is left for the right hand: it stays up until the left one
# lets go of its hold.
e.line(89, 12, 89.625)
save(e, 832, 29)
