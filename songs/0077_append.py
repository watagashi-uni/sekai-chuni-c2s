"""ワーワーワールド APPEND"""
from song import *
from c2s import RES
from draft import span
e = start()
pjsk = load_pjsk(sys.argv[1])
AIRS = {'U': 'AIR', 'L': 'AUL', 'R': 'AUR'}


def along(m, cells, width):
    """The TAP at m and the guide from it, with a trace every 1/8 on it: a SLIDE from the TAP with
    a node on each trace, ending on the last one (with its flick as AIR)."""
    t = e.t(m)
    g = next(l for l in pjsk.longs if l.kind == 'GUIDE' and l.tick == t)
    head = next(n for n in pjsk.notes if n.tick == t and not n.trace and abs(n.cell - g.points[0][1]) < 0.1)
    on = [n for n in pjsk.notes if n.trace and t < n.tick <= g.last and abs(n.cell - g.at(n.tick)[0]) < 0.1]
    e.c.lines = [l for l in e.c.lines if l.points[0][0] != t]
    cell, w = span(head.cell, head.width)
    e.cut(m, cell + w // 2)
    for n in on:
        c, v = span(n.cell, n.width)
        e.c.notes = [x for x in e.c.notes if not (abs(x.tick - n.tick) <= 2 and x.cell < c + v and c < x.cell + x.width)]
    e.slide(*((n.tick / RES, x, width) for n, x in zip([head, *on], cells, strict=True)),
            air=AIRS.get(on[-1].flick, ''))


def sweep(m, key, *flicks):
    """The note at (m, key) and the FLKs after it, (m, key) each: one SLIDE through them, nodes unseen."""
    h = e.note(m, key, ('TAP', 'CHR'))
    fl = [e.note(fm, fk, ('FLK',)) for fm, fk in flicks]
    e.c.notes = [n for n in e.c.notes if not any(n is x for x in [h, *fl])]
    pts = [(h.tick, h.cell, h.width, True)] + [(f.tick, f.cell, f.width, f is fl[-1]) for f in fl]
    e.c.longs.append(Long('SLD', pts, ex=h.kind == 'CHR'))


# 1-9: a TAP on one side with a guide from it zigzagging out and back (2 bars at 1 and 3, then 1 bar,
# then 1/2), a trace every 1/8 (0.19 s) on it, while the other hand flicks pairs on the off-beats. The
# draft has the traces as FLKs (1-5) or lifts them into AIR lines with the traces dropped (5-9), but
# the hand starts on a plain TAP and is led along the guide, never swiping (as 0450 75-78): a SLIDE
# from the TAP along each guide, a node on each trace. 8, 8.5, 9: the last trace is a critical
# sideways flick: AIR on the slide's end, as PJSK has it.
# The eighths sit on straight strokes. Mirror each turn at constant width.
wave = [0, 1, 2, 3, 4, 3, 2, 1]
along(1, [8 + x for x in wave*2 + [0]], 4)
along(3, [4 - x for x in wave*2 + [0]], 4)
for m in (5, 7): along(m, [12 - x for x in wave + [0]], 4)
along(6, wave + [0], 4)
along(8, [0, 3, 6, 3, 0], 4)
along(8.5, [11, 8, 5, 8, 11], 5)
# 18.375, 18.625, 18.75, 22.375, 22.625, 22.75, 47: a critical TAP on a hold whose head PJSK does
# not judge: the TAP is its head (ExTAP), not a CHR on top of it.
for m, key in ((18.375, 1), (18.625, 5), (18.75, 9), (22.375, 13), (22.625, 9), (22.75, 5), (47, 1), (47, 13)):
    e.cut(m, key); e.long(m, key).ex = True
# 28.75-29, 36.75-37: two taps 1/8 apart, each with a guide sweeping across and traces 1/32 on it, then
# a full-width critical flick up. The draft makes the first a SLIDE (four traces) but leaves the
# second (three) a CHR and three FLKs 0.05 s apart, the first pointing against the sweep: the same
# sweep, a SLIDE too.
sweep(28.875, 4, (28 + 29 / 32, 6), (28 + 30 / 32, 8), (28 + 31 / 32, 12))
sweep(36.875, 12, (36 + 29 / 32, 9), (36 + 30 / 32, 7), (36 + 31 / 32, 4))
# 30.75-31: the right hand's shaking slide works its way left onto the left hand's at 0-8 by 30.9375,
# its end unjudged, and traces 1/96 apart sweep from there back right to 13-16 by 31. The draft starts
# the sweep as a new slide 8 ticks (0.03 s) after the end, its head on keys just let go of; PJSK's
# finger goes straight on: one SLIDE, the sweep's head a hidden node. (The left hand's slide ends
# there in the same shape, so read back the sweep goes on from either: the same for the hands.)
a, b = e.long(30.75, 12), e.long(30 + 368 / 384, 6)
e.c.longs.remove(b)
a.points = [*a.points[:-1], (*a.points[-1][:3], False), (e.t(30) + 364, 0, 9, False), (*b.points[0][:3], False), *b.points[1:]]
# 54.5-57: two slides from 54.5; the left one closes to the middle at 54.75, where a critical slide
# starts on it and opens to the full width by 57, and the left one runs on under it, the same shape,
# its end unjudged: the same note twice. It ends where the critical one starts (6 ticks before, so its
# head stays its own). That head is struck by the right hand sweeping left over it (three critical
# traces 1/128 apart, 8-13 to 0-5), and the left one slides into it: an ExTAP. The first of the
# three FLKs points left, the way the sweep goes.
l = e.long(54.5, 1)
cut = e.t(54.75) - 6
x, w = l.at(cut)
l.points = [p for p in l.points if p[0] < cut] + [(cut, round(x), round(x + w) - round(x), True)]
e.long(54.75, 7).ex = True
e.note(54 + 286 / 384, 10).flick = 'L'
# 56-57: on the widening slide, the free hand holds a short slide, then a guide carries it across in
# 1/16 (0.09 s, a trace on the way) onto the next one's head, four times, side to side: it reaches
# each head's keys before its time: ExTAPs.
for m, key in ((56.0625, 5), (56.3125, 12), (56.5625, 4), (56.8125, 12)): e.long(m, key).ex = True
# check.py's notes on long notes: PJSK's own. 25-28: wide keys over a short hold; 33-36: a key over a
# slide's end; 40, 55-56, 65-68: keys on full-width slides (the shaking one at 40, the widening one at
# 55, the two closing in at 65), struck by the hand not holding them.

# 8: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(8, 12, 8.25, 12)
save(e, 77, 29)
