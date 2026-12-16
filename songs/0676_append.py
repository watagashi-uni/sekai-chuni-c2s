"""周年記念高難易度書き下ろし楽曲メドレー APPEND"""
from song import *
e = start()


def straight(l, m, m2):
    """A long note's glitch between m and m2 (it jumps or swells every few ticks, an effect) taken out."""
    l.points = [q for q in l.points if not e.t(m) < q[0] < e.t(m2)]


def struck_again(m, key):
    """PJSK cuts a hold here (the end of the first piece and the head of the next judge nothing) and
    puts a critical TAP on the cut: the note is let go of and struck again, by the hand that comes in
    beside it. The draft joined the pieces and left the TAP on the held keys, where no new touch can
    come. Two holds again: the first lets go 6 ticks early, the TAP is the second one's ExTAP head."""
    t = e.t(m)
    e.c.notes.remove(e.note(m, key, ('CHR', 'TAP')))
    l = next(l for l in e.c.longs if l.tick < t < l.last and any(q[0] == t and q[3] for q in l.points))
    i = next(i for i, q in enumerate(l.points) if q[0] == t)
    first, second = l.points[:i + 1], l.points[i:]
    first[-1] = (t - 6, *first[-1][1:3], True)
    new = Long('SLD', second, ex=True, air=l.air)
    l.points, l.air = first, ''
    for long in (l, new):
        if len({q[1:3] for q in long.points}) == 1 and not any(q[3] for q in long.points[1:-1]): long.kind, long.points = 'HLD', [long.points[0], long.points[-1]]
    e.c.longs.append(new)


# 28.5: a slide that wiggles one key every 1/12, an effect: a hold over both places.
e.drop(28.5, 13); e.hold(28.5, 28.75, 12, 4)
# 34-34.5: the two halves swell and shrink every 1/32 before they cross: straight until they move.
for key in (1, 9): straight(e.long(34, key), 34, 34.5)
# 46.375-46.875: the slide flashes out to each critical TAP for a tick: an effect.
straight(e.long(46.375, 6), 46.5, 46.875)
# 67-70: the slides at the edges glitch over the field every few ticks: held straight until they close in at 70.
for key in (1, 12): straight(e.long(67, key), 67, 70)
# 70-73.5: a critical hold in the middle starts while both hands hold the slides at the edges, and
# those cross over it at the end (73-73.5): a third hand. The two slides and their crossing stay;
# the middle one is struck by a thumb (an ExTAP) and not held. All three lift at 73.5 in PJSK; the
# slides still do.
e.unhold(70, 8, 'CHR')
# 92.58-93.5: two rows of traces 0.05 s apart, each place touched twice, that move left and back,
# a hand each (narrow traces creeping along): two narrow SLIDEs. The trace over the whole field that
# flicks up at 93.5 is where both end: they lift there.
e.clear(92.58, 93.51, ('FLK',))
for path in (((92.5833, 8), (92.6667, 7), (92.75, 5), (92.8333, 4), (92.9167, 2), (93, 1), (93.0833, 0), (93.1667, 1), (93.25, 2), (93.3333, 4), (93.4167, 5), (93.5, 5)),
             ((92.625, 12), (92.7083, 11), (92.7917, 9), (92.875, 8), (92.9583, 7), (93.0417, 5), (93.125, 4), (93.2083, 5), (93.2917, 7), (93.375, 8), (93.4583, 9), (93.5, 9))):
    e.slide(*[(m, cell, 3, i == 0) for i, (m, cell) in enumerate(path)], air='AIR')
    e.c.longs[-1].points[-1] = (*e.c.longs[-1].points[-1][:3], True)
# 102.75: three TAPs side by side, three guides from them to the right with traces on them, flicks up
# at their ends. The draft made three AIR lines of them, but they start on plain TAPs, not flicks: the
# hands sweep over the floor. The traces as FLKs, the flicks at the end as ExTAPs with AIR.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(102.75)]
for key in (1, 5, 9): e.kind(102.75, key, 'TAP')
for m, cells in ((102.8125, (1, 5, 9)), (102.875, (2, 7, 11)), (102.9375, (4, 8, 12))):
    for cell in cells: e.add('FLK', m, cell, 3, flick='R')
for key in (6, 10, 14): e.air(103, key, 'AIR')
# 106.25: one hand sweeps the traces 1/32 from the right edge to the left and back, the other strikes
# the pair 0-11 and flicks up every 1/4. Here the sweep turns over that pair: three hands. The pair
# goes (the hand that flicked up at 106 stays up until 106.5); the sweep is whole.
e.cut(106.25, 2); e.cut(106.25, 8)
# 113.8-114.6, 150.17-150.92: traces rubbed into the head of a hold 0.02 s on: the hand is on its keys
# before it comes (as with a slide swept onto a note): ExTAP heads.
for m, key in ((113.8125, 1), (114.0625, 13), (114.3125, 1), (114.5625, 13), (150.171875, 9), (150.421875, 5), (150.671875, 9), (150.921875, 5)):
    e.long(m, key).ex = True
# 119.5-124.6: six guides side by side over the whole field for five measures, none judged: the
# columns the TAPs then fall in. Not AIR lines (the draft's six, one hand to each): a flick to the left
# over the whole field, then lines between the columns (MarbleBlue. 108).
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(119.5)]
n = e.note(119.5, 8); n.kind, n.air = 'TAP', 'AUL'
for x in (3, 5, 8, 11, 13): e.draw((119.5, x), (124.6, x))
# 155.125-158.875: a hold on one side for 1.75 measures, critical TAPs beside it every 1/8, and
# critical traces that flick up every 1/16, over the whole field between and over the held half on
# the beats. The held hand cannot flick: the ones on its half go (the first is the hold's head, an
# ExTAP; the last is its end, which lifts), the ones over the field are FLKs over the free half.
for m, m2, key, side in ((155.125, 156.875, 12, (0, 8)), (157.125, 158.875, 3, (8, 8))):
    l = e.long(m, key); l.ex, l.air = True, 'AIR'
    l.points[-1] = (e.t(m2), *l.points[-1][1:])
    for n in [n for n in e.c.notes if n.kind == 'FLK' and e.t(m) <= n.tick <= e.t(m2)]:
        if n.width == 16: n.cell, n.width = side; n.flick = 'L' if side[0] == 0 else 'R'
        else: e.c.notes.remove(n)
# 160.625-161.125: critical traces 1/64 apart that sweep from left to right every 1/8, beside the
# critical TAPs at the left that start each: one hand strikes, one scrubs the right half 1/16 (0154).
e.clear(160.63, 161.12, ('FLK',))
for i in range(1, 8): e.add('FLK', 160.625 + i / 16, 8 + (0 if i % 2 else 2), 6, flick='L' if i % 2 else 'R')
# 163.125, 163.625: a sweep of traces 1/32 ends on a guide that stays where it is for 1/4, then sweeps
# back. The hand rests on the floor there (the draft lifted it in an AIR line): a hold, ExTAP head.
for m, key, cell in ((163.125, 1, 0), (163.625, 13, 11)):
    e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(m)]
    e.cut(m, key); e.cut(m + .25, key)
    e.hold(m, m + .25, cell, 5, ex=True)
# 165.875-170.375, 188.75, 190.75: holds struck again where they go on (see struck_again); the last first.
for m, key in reversed(((165.875, 5), (166.125, 9), (166.375, 9), (167.875, 5), (168.125, 9), (168.375, 9),
               (169.875, 5), (170.125, 9), (170.375, 9), (188.75, 8), (190.75, 8))):
    struck_again(m, key)
# 180.25-180.5: traces 1/48 all over the field, then a flick up over all of it: a scrub of 1/16, left and right.
e.clear(180.26, 180.49, ('FLK',))
for i in range(1, 4): e.add('FLK', 180.25 + i / 16, 0 if i % 2 else 5, 11, flick='L' if i % 2 else 'R')
# 186.5-187: a critical flick up over the whole field, then twelve wide traces that flick up 0.04 s
# apart in about the same place: the same flick up again and again. Both hands up in two AIR lines to
# the last one, a plate where each flick was (the scroll slows a little here, to 0.75).
e.clear(186.51, 187.01, ('FLK',))
e.split(186.5, 8)
for key in (1, 14): e.line(186.5, key, 187)
e.plates(*((m, cell, w, 5.0) for m, cell, w in ((186.5417, 3, 13), (186.5833, 5, 11), (186.625, 8, 8), (186.6667, 4, 9), (186.7083, 0, 11),
           (186.75, 3, 11), (186.7917, 5, 11), (186.8333, 3, 12), (186.875, 0, 13), (186.9167, 0, 15), (186.9583, 0, 16), (187, 0, 16))))
# 192.5: a critical flick up over the whole field, and two holds that start under its right half: the
# left hand flicks up, the right one holds.
e.note(192.5, 4).width = 8
for key in (10, 13): e.long(192.5, key).ex = True
# 200.25: the critical slide swells and shrinks every few ticks on its way to the right: straight.
l = e.long(200.25, 9)
l.points = [l.points[0], (e.t(200.359375), 8, 4, False), (e.t(200.421875), 12, 4, False), l.points[-1]]
# 218-218.5: a critical hold over the whole field, and on it traces that flick up every 1/64. One hand
# holds the left half and lifts at the end; the other strikes the right half and is up in an AIR line
# to the end, a plate for each critical flick (0487's 125); the plain ones between are the same movement.
e.drop(218, 8); e.clear(218.01, 218.5, ('FLK',))
e.hold(218, 218.5, 0, 8, air='AIR')
e.add('CHR', 218, 8, 8); e.line(218, 12, 218.5)
e.plates(*((218 + k / 384, 8, 8, 5.0) for k in (12, 36, 48, 60, 78, 96, 114, 126, 138, 162, 180)))
# A critical TAP on the head of a hold or slide whose own head PJSK does not judge (187.75-190.25,
# 195.5, 208.875, 212.875, 216.875): it is that head. One note, an ExTAP head.
for l in e.c.longs:
    n = next((n for n in e.c.notes if n.tick == l.tick and n.kind in ('TAP', 'CHR') and (n.cell, n.width) == tuple(l.points[0][1:3])), None)
    if n: e.c.notes.remove(n); l.ex = True
# Left as PJSK has them (check.py lists notes on long notes there):
# 43: a slide that sweeps to the right every 1/4 with a TAP over the whole field on its turns: the
# other hand's. 49, 55-57: a slide that jumps to each TAP as it comes: the hand slides onto it (ExTAP).
# 79-85: TAPs inside wide holds and on a hold over the whole field, for the hand that is not holding.
# 138-139: two holds a hand and a broad TAP over one of them for the other hand.
# 216.03: the trace flick over the critical flick it starts on is one with it (the draft's rule).
save(e, 676, 37)
