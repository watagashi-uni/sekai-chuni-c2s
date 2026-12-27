"""ULTIM@TE☆BE∀M!! APPEND"""
from song import *
e = start()


def heads(m):
    return [l for l in e.c.longs if l.tick == e.t(m)]


# 0, 88.125, 106.625: four flicks over the field (left, up, up, right) with three trace flicks up laid
# over them. Two hands, a half each, all four lifted; the traces are the same movement and go, and the
# keys they squeezed get their width back.
for m in (0, 88.125, 106.625):
    e.c.notes = [n for n in e.c.notes if not (n.tick == e.t(m) and n.kind == 'FLK')]
    for n, cell in zip(sorted((n for n in e.c.notes if n.tick == e.t(m)), key=lambda n: n.cell), (0, 4, 8, 12)): n.cell, n.width = cell, 4
# 86.25: the same, two flicks and a trace up over the whole field: the trace goes.
e.cut(86.25, 8)
# 3: two slides from the edges run into the middle and then shake over the whole field until they
# end at the edges flicking out: an effect, kept. The trace flicks up over the ends are the same
# flick: no FLK on long-note tails.
e.cut(3.875, 4); e.cut(3.875, 12)
# 5-10.5: two slides shake every 1/16 on the critical slide in the middle and then, from 9, lie on
# the two side slides that start at 8.5: an effect on them, kept.
# 9: the critical slide ends with a flick up, but both hands are on the side slides that pass over
# it there and sweep out to the edges: no AIR.
e.long(9, 8, end=True).air = ''
# 12.5-14.5, 28.96, 29.38, 51.25-52, 70.25, 83.25: side slides whose edges saw or that jump to and fro
# every tick, slides that swap places, zigzag outlines: effects, kept as PJSK draws them.
# A critical trace that only marks the end of a slide: the hand is there already, and an ExTAP would
# have to be struck on the keys still held.
for m, *keys in ((12.5, 6, 9), (14.5, 1, 14), (29.25, 13), (29.625, 1), (60.75, 1), (64.75, 1, 14), (92.5, 14)):
    for key in keys: e.cut(m, key)
# 75.81-76: a stair of short holds, each ending under a narrower trace: tails, not FLKs.
for m, key in ((75.8125, 14), (75.875, 12), (75.9375, 8), (76, 5)): e.cut(m, key)
# 48: a trill between two slides that close in, 1/16 for a bar and a half: each hand holds its slide
# and the inner fingers trill against it (check.py's "narrow TAPs creep" is this; they alternate).
# 69.75: a trill of one-key notes in the middle, 0.1 s apart: as in PJSK.
# 49: the slides end flicking up and guides run from there down the stairs that follow. The stairs
# sweep the field three times, 0.04 s a step: both hands. No AIR lines; the guides only lead the hands.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(49)]
for key in (1, 14): e.long(49, key, end=True).air = 'AIR'
# 42.25: the leftward slide is answered by five left-going
# traces from the right wall. Sweep all five, so the other hand
# can start the alternating taps at 42.5.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(42.25)]
e.cut(42.25, 11)
e.cut(42.5, 0)
for i, x in enumerate((11, 8, 5, 3, 0)):
    e.add('FLK', 42.25+i/16, x, 6 if x == 5 else 5, flick='L')
# 102.75: the two slides end at the edges as the wide critical slide starts between them; the trace
# flicks up on their ends cannot be lifted while the hands lie on that head: no FLK, no AIR.
e.cut(102.7526, 1); e.cut(102.7526, 14)
# 102.75: its head is not judged in PJSK; the critical TAP on it is: one ExTAP head, the TAP's keys.
l = e.long(102.75, 8); e.cut(102.75, 8); l.ex = True; l.points[0] = (l.tick, 4, 8, True)
# 103.25-106.25: that slide widens to the whole field under full-width sweeps of TAPs: kept, with its
# flick up at the end. A long note with keys struck on it is the game's own way: the hands on the keys
# are on the slide too, any touch holds it.
# The short guides drawn on it (102.9-103.3) would stand alone among the sweeps: not drawn.
e.c.crushes = [z for z in e.c.crushes if not e.t(102.75) <= z.tick < e.t(104)]
# 105.75: four descending triples across the broad strip.
# Each row of up traces is one stroke to the left. Keep the
# twelve narrow keys and the single lift off the strip at 106.25.
for i in range(4): e.flicks(105.75 + i/8, 1/24, 'LLL')
# 110.875, the end: four flicks up, a critical trace in the gap between them, and guides that rise
# to the last beat. The trace is the same movement as the flicks: it goes, the keys beside it close
# the gap. The scroll leaps (10000x) right after, so the guides are never seen: no AIR lines, nothing drawn.
e.cut(110.875, 8)
e.place(110.875, 5, 4, 4); e.place(110.875, 10, 8, 4)
e.c.crushes = [z for z in e.c.crushes if not e.t(110.875) <= z.tick < e.t(111.3)]
# 110: three consecutive rows of flicked traces step right to
# left. Each clears the field in one swipe before the next begins.
for m in (110, 110.1875, 110.3125): e.swipe(m, 14, 'L')

# 59: both brushes go left. They pass the keys of the next
# left tap only 62 ms before it is struck.
e.flow(59.375, 60)
e.kind(60.0625, 1, 'CHR')

# 24: hold both slide releases up to the next chord.
e.line(24.375, 0, 24.625, 0)
e.line(24.375, 11, 24.625, 9)

# 72.125: the left can lift off the full-width strip under the right
# taps. Bring it down on the next slide as the right hand lifts.
e.air(72.125, 0)
# 32.9583: flick up off the right tip while the left prepares the new
# head. At 72.625 the right sweep returns to the edge for the other
# half of the outward pair.
e.air(32+23/24, 13)
e.air(72.625, 12, 'AUR')
save(e, 783, 38)
