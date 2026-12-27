"""ペンタトニック APPEND"""
from song import *
from draft import span
e = start()
pjsk = load_pjsk(sys.argv[1])
ends = lambda m, key: [l for l in e.c.longs if abs(l.last - e.t(m)) <= 2 and l.points[-1][1] <= key < sum(l.points[-1][1:3])]
# 4.5-4.68: three slides meet in the middle (the middle one flicks up), then two long notes with neither head
# nor end leap from edge to edge every 1/96 and close in again: an explosion. As SLIDEs (the draft) they
# are two heads to strike on the slides' ends and a path no hand can follow: drawn with trails as PJSK
# draws them, nothing to strike. Both outer slides end on the beat at 4.5.
for key in (5, 10): e.drop(4.5, key)
for l in [l for l in pjsk.longs if l.kind == 'SLD' and not l.head and e.t(4.5) <= l.tick <= e.t(4.625)]:
    e.draw(*((q[0] / 384, q[1] + q[2] / 2) for q in l.points))
# 4: a slide starts on 9-13 just beside the two held ones (check.py's note on a long note): PJSK's own.
# 6.375-6.5, 8.5-8.625: guides standing on the ends of long notes inside PJSK's 10000x scroll: beams that shoot
# up the screen. Drawn as trails, as the draft does (an effect of the scroll, not a line behind a note).
# 9-12.5: one hand holds a slide that snakes from edge to edge, while the other strikes a critical tap over
# the whole field flicked up every half bar, its traces running to the edge it strikes next. The hand goes
# up from the tap (AIR); a FLK 0.047 s after it would have to be rubbed on the floor by that lifted hand:
# the traces are the way the flick goes. (compare.py lists them.) The full-width taps lie over the snake
# (check.py): the hand on the snake has its share of them.
for k in range(8):
    m = 9 + k / 2
    e.c.notes = [n for n in e.c.notes if not (n.kind == 'FLK' and e.t(m) < n.tick <= e.t(m + 1 / 16))]
# 12.73-12.89: the two slides held together since 11 part and each flicks left at its end, then two guides
# with traces (critical and plain by turns, 1/64 apart) carry both on to the left side. The draft makes one
# zigzag SLIDE through all the traces, with a head of its own 0.03 s after one end, and lifts the other end.
# The hand sweeps on: each slide goes on along its own guide, through its traces; no lift.
e.drop(12.7656, 6)
for m, key, crit in ((12.75, 12, False), (12.7344, 9, True)):
    l = e.long(m, key, end=True)
    run = [n for n in pjsk.notes if n.trace and e.t(12.76) <= n.tick <= e.t(12.9) and n.crit == crit]
    # Mark where the hand leaves the original slide for its guide.
    l.points[-1] = (*l.points[-1][:3], True)
    l.points += [(n.tick, *span(n.cell, n.width), n is run[-1]) for n in run]
    l.air = ''
# 15.25, 15.75, 19, 19.5, 20: critical traces swipe off a slide's end (or off a new slide's head) to one side:
# the FLKs go that way (the draft has them by the side of the field).
for m, key, way in ((15.2656, 8, 'L'), (15.7656, 6, 'R'), (19.0156, 9, 'L'), (19.5156, 8, 'L'), (20.0156, 7, 'L')):
    e.note(m, key, ('FLK',)).flick = way
# 18, 18.25, 18.5: a hold's end (then a critical tap) swiped left by two critical traces 0.023 s apart: one
# swipe. The first is two keys wide and the draft made it a TAP (a second touch 0.023 s after the hand let go):
# FLK, as the second.
for m in (18.0156, 18.2656, 18.5156): e.kind(m, 4, 'FLK'); e.note(m, 4).flick = 'L'
# 19-21: slides added one by one at the right edge, each with a swipe of its own to the left: PJSK's (check.py's
# notes on long notes); the five ends fan out to the left, one AIR a hand (draft).
# 28.625-30.25: holds and taps, each nudged a lane outwards by a guide 0.016 bar long onto a trace: swipes
# (FLKs) the way they go. The critical ones (28.77, 30.02, 30.27) the draft made ExTAPs, a second touch
# 0.023 s after the first: FLKs like the plain ones beside them.
for m, key, way in ((28.7656, 6, 'L'), (30.0156, 10, 'R'), (30.2656, 12, 'R')): e.kind(m, key, 'FLK'); e.note(m, key).flick = way
# 30.5, 33.25-33.75: a tap swept by a guide (and a trace) onto the head of a slide 0.016-0.023 s later, on
# shared keys: two touches no hand can part. One slide from the tap (an ExTAP head where it is critical).
# (compare.py lists the two heads at 30.5: they are on the taps now, 6 ticks earlier.)
for m in (30.5, 30.5, 33.25, 33.5, 33.75):
    t = e.t(m)
    tap = next(n for n in e.c.notes if n.tick == t and n.kind in ('TAP', 'CHR'))
    l = min((l for l in e.c.longs if 0 < l.tick - t <= 6 and l.kind == 'SLD'), key=lambda l: abs(l.points[0][1] - tap.cell))
    # The trace samples the short diagonal. The step is the real head.
    entry = Long('SLD', [(t, tap.cell, tap.width, True), l.points[0]])
    trace = [(n.tick, *entry.at(n.tick), False) for n in pjsk.notes if n.trace and t < n.tick < l.tick]
    e.c.notes.remove(tap)
    l.points[:0] = [entry.points[0], *trace]
    l.ex = tap.kind == 'CHR'
# 33.26-34.5: three critical slides meet on the left and peel off one by one, each swiped right off its end
# (a flick right): FLKs (draft).
# 36-37: critical taps with short guides standing on them and plain traces where earlier ones were: ExTAPs
# and FLKs spreading outwards (draft); 37: the full row, then the scroll leaps.
# 41.75: the slide widening to 0-8 ends on a long note of no length with a flick left (the draft drops it):
# AUL on the slide's end, as the other hand's slide sweeps in over it.
for l in ends(41.75, 2): l.air = 'AUL'
# 43-43.5: five slides from left to right, each ending on the right with a flick as the next starts on the
# left: the hands take turns, each lifting every 1/4 (0.37 s). thin_airs() saw them all in the right half
# and kept only the last; each is its hand's.
for m, air in ((43, 'AUR'), (43.125, 'AIR'), (43.25, 'AIR'), (43.375, 'AIR')): e.long(m, 13, end=True).air = air
# 49-50: the two guides on the wide hold turn into unjudged branches
# at 49.75. Share the original attack and follow each half to its
# own outward lift. Neither needs another press in the middle.
body = e.long(49, 7)
e.c.longs.remove(body)
for x, key in ((0, 5), (8, 8)):
    arm = e.long(49.75, key)
    stem = [body.points[0], (body.tick + 2, x, 8, False)]
    stem.extend((t, x, 8, v) for t, _, _, v in body.points[1:])
    arm.points[:1] = stem + [(arm.tick + 2, *arm.points[0][1:3], False)]

# 51.375: a slide starts over 9-16 beside the held ones, all ending flicked up at 51.5: PJSK's own.
# 54-55.75, 56-57: critical taps starting long notes with no head of their own: an ExTAP with the long note's
# head (draft). 55.25-55.75: only the last end of each hand lifts (draft): the others let go while the hand
# still holds its neighbours.
# 57.25-57.75: the five holds end 1/8 apart, each flicked up, and each released key is struck again (critical
# traces on a guide standing there) every 1/8 until all five flick up together at 57.75. The left hand holds
# 3-8, the right 8-16; neither can lift before its last hold ends. The draft lifts the left hand at 57.25 and
# makes AIR lines of the next two while the same hands strike: hands.py finds no way. Each hand stays down,
# lets go of its holds one by one and strikes the keys it let go of (ExTAPs), and both go up at 57.75.
e.c.lines = [l for l in e.c.lines if not e.t(57.3) <= l.points[0][0] <= e.t(57.55)]
for l in ends(57.25, 4): l.air = ''
for m in (57.375, 57.5, 57.625): e.kind(m, 4, 'CHR')
for key in (4, 12): e.kind(57.75, key, 'CHR'); e.note(57.75, key).flick = ''
for key in (4, 6, 9, 12): e.air(57.75, key, 'AIR')
# 64.125-66: the hold in the middle starts on a trace where both hands are already, on the slides (check.py's
# note on a long note: PJSK's own, as the scroll slows to the end): ExTAP.
e.long(64.125, 7).ex = True

# 42, 52 and 53: sustain the slide releases over the long notes on the
# other side. Land on the next slide for that hand.
for m, x in ((42, 11), (42.5, 11), (52, 0), (52.5, 0), (53, 0)):
    e.line(m, x, m+0.25, x)
save(e, 585, 30)
