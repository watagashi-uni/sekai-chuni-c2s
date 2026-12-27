"""チルノのパーフェクトさんすう学園 APPEND: writing on the held notes.

draft.py draws it (Let's Go! Go! Go!, a face, ゆっくりしていってね, バカ and ⑨) as
black ribbons. The rest is here."""
from song import *
e = start()
# 7: the head is as wide as the note is right after it, and as the traces on it.
l = e.long(7, 7); l.points[:2] = [(l.tick, 0, 16, True)]; l.ex = True
# 17: "Let's Go! Go! Go!" in broad letters that swell and taper: a line down their middle is no letter. By hand.
BANG = [[(14, 1), (14, .32)], [(14, .12), (14, 0)]]
GO = [arc(3.6, .5, 2.9, .5, .3, 1.8, 14) + [(6.2, .5), (4, .5)], arc(9.6, .27, 2, .27, 0, 2, 14)] + BANG
LETS = [[(.8, 1), (.8, 0), (3.4, 0)], [(4.9, .28), (7.5, .28)] + arc(6.2, .28, 1.3, .25, 0, 1.75, 12), [(10, 1), (10, 0)], [(8.7, .72), (11.3, .72)],
        [(12.6, 1), (12.6, .85)], [(15.3, .42), (14, .52), (12.8, .4), (15.2, .14), (14, 0), (12.7, .1)]]
e.c.crushes = [z for z in e.c.crushes if not e.t(17) <= z.tick < e.t(18)]
for m, lines in ((17.016, GO), (17.141, GO), (17.391, GO), (17.516, LETS)): write(e, m, 36/384, lines)
# 25 and 81: nine gold up traces taper away from one edge. Follow
# each edge in the air, pulsing once per beat. The opposite tap at
# 25.5 and both gold slide heads at 81.5 stay on their own beats.
for m in (25, 81):
    e.up_run(m, m + .5, 9, actions=(m + .25,))
for x in (0, 8): e.long(81.5, x).ex = True
# 43.5: the right hand holds the note beside this one, and lifts with it at 44.
e.air(43.5, 13, '')
# 48.75-50: stairs over the whole field, 1/16, past the note held in the middle: both hands are in them.
# Keep the original middle six keys up to the release.
e.drop(48.75, 7); e.hold(48.75, 48.9375, 5, 6)
# 50-54: the five stacked slides share a path. Strike the two intermediate
# heads with the free hand. At 53 follow the original pair through the crossing
# and lift on their own sides at 54, keeping the middle bend and both widths.
e.drop(51, 1); e.drop(52, 12)
for m, cell, w in ((51, 0, 4), (52, 11, 5)): e.add('CHR', m, cell, w)
for m in (50, 53): e.long(m, 1).ex = True
# 56, 56.5, 57: ① ② ⑨ out of critical traces, 6 to 12 ticks a row and up to four in one: a picture to
# rub over. Here they are held, and drawn on the note like everything else in this chart.
ROW = 12
for m, m2, figure in ((56, 56.25, 1), (56.5, 56.75, 2), (57, 57.5, 9)):
    e.clear(m, m2 + .01)
    # 56-57.5: all the strokes are traces. Remove the draft sweeps too,
    # otherwise the digits add slide heads on top of the full-width hold.
    e.c.longs = [l for l in e.c.longs if not (e.t(m) <= l.tick and l.last <= e.t(m2))]
    e.hold(m, m2 + ROW / 384, 0, 16, ex=True)
    high = m2 - m + ROW / 384
    write(e, m, high, [arc(8, .5, 6.6, .44, 0, 2, 32)])
    write(e, m + .2 * high, .6 * high, FIGURES[figure], 8, 2.2)
# 65.25-65.5: four guides, two a hand, out and in again: a hand a side, lifted from one wide note to the next.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(65.25)]
e.clear(65.25, 65.26); e.clear(65.5, 65.51)
for cell in (0, 8):
    l = e.long(65.5, cell + (4 if cell == 0 else 0)); l.points[:2] = [(l.tick, cell, 8, True)]; l.ex = True
    e.add('CHR', 65.25, cell, 8)
    e.line(65.25, cell, 65.5, cell)

# 18-28: sustain the flicks over the long notes on the other side. Land
# on the next tap for that hand.
for m, x, y in ((18.375, 12, 8), (22.375, 0, 4), (26.375, 0, 0), (28.375, 12, 12)):
    e.line(m, x, m+0.25, y)
# 54 and 65: hold both slide releases up to the next chord.
for m, x, y in ((54, 4, 0), (54, 8, 12), (65.75, 0, 1), (65.75, 8, 9)):
    e.line(m, x, m+0.25, y)
# 61: both hands rise on the chord. Land the right on the slide and let
# the left finish in the air.
e.line(61.25, 0, 61.5)
e.line(61.25, 11, 61.5, 12)

# 72.625: lift the right pair together, as at 72.875. On the left pairs
# the outer key cues the lift so the centre is free for either hand.
e.air(72.625, 11, 'AUR')

# 45: each outside tap sends three traces to the opposite half. The
# faster answer from the gold tap has four, including the first one
# just outside that tap.
for i, way in enumerate('LRLR'):
    e.flicks(45 + i/8 + 1/64, 1/64, way * 3)
e.add('FLK', 45.5 + 3/384, 8, 5, flick='L')
e.flicks(45.5 + 3/384, 3/384, 'LLLL')

# 41: both zigzags end on the edges as the critical strip
# opens across them. Strike in the gap and take it in to the up.
e.handoff(41, 5, 8)
save(e, 624, 30)
