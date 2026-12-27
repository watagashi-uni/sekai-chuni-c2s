"""のだ APPEND"""
from song import *
from draft import drawing
e = start()
pjsk = load_pjsk(sys.argv[1])
# 0, 14.875, 15.375: a scribble of thin slides nobody judges: a line, on the empty field and on the two holds.
for m, color in ((0, 'GRY'), (14.875, 'BLK'), (15.375, 'BLK')):
    at = {(q[0] / 384, q[1] + q[2] / 2) for l in pjsk.longs if not l.head and not l.end and e.t(m) <= l.tick < e.t(m + .44) for q in l.points}
    e.draw(*sorted(at), color=color)
e.c.longs = [l for l in e.c.longs if l.kind == 'HLD' or l.tick not in (e.t(0), e.t(14.875), e.t(15.375))]
# 10.5, 12, 12.5, 20.5: slides that shake or flare up for a moment: effects, kept as PJSK draws them.
# 23.25-24: one hand stays on the middle while the other sweeps over it, right to left and back. PJSK cuts the
# held note up around the sweep: here it is one, and the sweep has all its keys, 1/32 apart.
for m, key in ((23 + 156/384, 10), (23 + 252/384, 5)): e.drop(m, key)
l = e.long(23.25, 1)
l.points = [q for q in l.points if q[0] <= e.t(23.35)] + [(e.t(23.875), 4, 8, False), (e.t(23.96875), 0, 4, False), (e.t(24), 0, 4, True)]
# (to the left: dense flicks, a SLIDE from the TAP; back: the stair of keys)
e.c.notes = [n for n in e.c.notes if not (n.tick == e.t(23.375) and n.cell == 12 or n.tick == e.t(23.5) and n.kind == 'FLK')]
e.slide((23.375, 12, 3), (23 + 156/384, 9, 3, True),   # (a head in PJSK there: a node shown)
         (23 + 168/384, 7, 2, False), (23 + 180/384, 4, 3, False), (23.5, 1, 3))
for t, key in ((276, 10), (288, 13)):   # (the first may be the end of a piece dropped above)
    e.c.notes = [n for n in e.c.notes if not (abs(n.tick - e.t(23 + t/384)) <= 2 and n.cell <= key < n.cell + n.width)]
for t, cell, w in ((252, 4, 3), (264, 7, 2), (276, 9, 3), (288, 12, 3)): e.add('CHR' if w > 2 else 'TAP', 23 + t/384, cell, w)
e.long(23.875, 11).ex = True
# 24-24.5: the middle slide grows twice. Each new pair lies over it and
# the hands can stay on their own halves. Keep the widening paths and
# give the overlapping heads yellow starts so the thumbs can join in.
for m, key in ((24.1875, 4), (24.375, 12)): e.long(m, key).ex = True
# 26.5, 67: four slides side by side on the way to one place (two places): one a hand, over the keys of both.
for key in (1, 5, 9, 13): e.drop(26.5, key); e.drop(67, key)
e.slide((26.5, 0, 8), (26.75, 5, 3), air='AIR'); e.slide((26.5, 8, 8), (26.75, 8, 3), air='AIR')
for x, y in ((0, 0), (8, 13)): e.slide((67, x, 8), (67.0833, 1.5 * (x > 0) + x, 6.5, False), (67.25, 3.75 * (x > 0) + x, 4.25, False), (67.5, y, 3, False), (70, y, 3), ex=True)
# 26.75-27: both hands flick up off those and come down on 27. The guides between are a scribble, not a way to go.
e.c.lines = [x for x in e.c.lines if x.points[0][0] != e.t(26.75)]
e.line(26.75, 6, 27, 3); e.line(26.75, 9, 27, 12)
# 34-34.5: two slides a hand, the second struck at the edge while the first has gone to the middle: the first
# lets go there, and the hand goes the rest of the way with the second, where the two are together anyway.
for key, cell in ((2, 5), (13, 8)):
    e.drop(34.0, key); e.slide((34, 0 if key == 2 else 11, 5), (34.0625, cell - 2.7 if key == 2 else cell + .6, 4.2, False), (34.125, cell - .6 if key == 2 else cell, 3.4, False), (34.17, cell, 3), ex=True)
# m35: the left slide has no release. It catches the
# full-width trace as the right slide lifts. Keep the step
# to full width and the narrowing line without a fresh head.
left = e.long(34.8125, 2)
right = e.long(34.8125, 13)
tail = e.long(35, 8)
left.points[-1] = (e.t(35)-1, 5, 6, False)
left.points.extend([tail.points[0], (e.t(36.75), 6, 4, True)])
left.air, right.air = tail.air, 'AIR'
e.c.longs.remove(tail)
# 36, 36.5: more slides from either side that run into that one: they end where they are in it. A hand has
# its half of the wide one and those on its side.
for m, m2, keys in ((36, 36.47, (2, 13)), (36.5, 36.75, (3, 12))):
    for key, cell in zip(keys, (6, 8)): l = e.long(m, key); l.air = ''; l.points = [q for q in l.points if q[0] < e.t(m2) - 4] + [(e.t(m2), cell, 2, True)]
# 40.25, 40.75: a trace over the whole width while two holds are held: a node on both, not on the one.
for m, keys in ((40.1875, ((4, 3), (9, 3))), (40.6875, ((2, 3), (11, 3)))):
    for cell, w in keys: e.drop(m, cell + 1); e.slide((m, cell, w), (m + .0625, cell, w), (m + .1875, cell, w))
# 43-44: a column of short notes nobody judges, that grows up to the one that is held for four bars: drawn.
for m in (43.125, 43.25, 43.375): e.drop(m, 8)
column = [l for l in pjsk.longs if e.t(43.1) < l.tick < e.t(43.99) and not l.head]
e.c.crushes += drawing(column, 'GRY', e.c.seconds(48) / 48)
e.long(44, 8).ex = True
# 51.75: the two headless slides grow from critical taps to full width.
# Use the taps as yellow heads. The hands can follow the overlapping
# steps and meet in the centre without clipping the slides to half width.
for key in (1, 14):
    e.cut(51.75, key)
    e.long(51.75, key).ex = True
# Slides and holds that start on a trace, at the end of a swipe: ExTAPs.
for m, key in ((29.75, 13), (30, 2), (33.75, 13)): e.long(m, key).ex = True
# 19.65625 and 19.90625: four traces in each direction between
# the curves. Follow the last trace's real side flick from the start.
e.swipe(19 + 21/32, 10, 'L')
e.swipe(19 + 29/32, 4, 'R')
# The first swipe still passes through the next head's keys.
e.long(19.75, 12).ex = True

# 29 and 33: sweep from one hold to the other and back, with
# all three arrows in each group pointing at the arrival.
for m in (29, 33):
    e.flow(m+.625, m+1)

# 25: sustain the central flick over the rest and land on the tap.
e.line(25.5, 5, 25.6875, 7)

# 64: each side flick spans two fingers. Lift the full left pair, then
# the right pair. The last centre flick is on the left beside its plain
# attack.
e.air(64, 5, 'AUL')
e.air(64.125, 12, 'AUR')
e.air(64.25, 5, 'AUL')

# 30.25-30.75: the two zero-length holds lead to expanding
# half-width guides. Alternate right and left, lifting from
# each tip. Leave both taps at 30.375 on the floor.
e.guide_up(30.25, 11, 30.5)
e.guide_up(30.5, 0, 30.75)
save(e, 558, 33)
