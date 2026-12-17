"""snooze APPEND"""
from song import *
e = start()
pjsk = load_pjsk(sys.argv[1])
# 17.625, 23: check.py's 3 hands are two. 17.625: a slide narrowed to the middle with keys at both edges
# (one hand holds it and strikes its own edge, as hands.py finds). 23: a slide head 8 keys wide between
# two side keys: each hand takes a side and half of the head.
# 30.75: critical taps each with a critical trace on them 1/64 later, stepping left: short HOLDs (draft).
# 39.5-39.8125: a two-lane critical trace that creeps left a lane every 0.1 s: PJSK's finger slides along it;
# as TAPs and ExTAPs of 2 and 3 keys overlapping each other none can be hit well. One narrow SLIDE through them.
from draft import span
run = [n for n in pjsk.notes if n.trace and e.t(39.5) <= n.tick <= e.t(39.8125)]
assert len(run) == 6 and e.clear(39.5, 39.85, ('TAP', 'CHR')) == 6
e.slide(*((n.tick / 384, *span(n.cell, n.width), n is run[0] or n is run[-1]) for n in run), ex=True)
# 40.5-41.2: full-width keys over the slides: PJSK's own (check.py's notes on long notes).
# 68-75.5: a guide stays at one edge for a bar or two while that hand flicks up on it again and again,
# 1/32 to 1/8 apart, and the other hand plays the tune; then the sides swap. The draft lifts that hand
# into an AIR line along the guide, but under two of them (68-70, 72-74) it still has the flicks as FLKs
# on the floor, which the lifted hand cannot strike. One AIR line each, and a plate on it where each flick
# is (the 0120 way, 幾望の月 11.5 every 1/32): the hand stays up and beats in the air. Where the line comes
# down on the guide's last flick (a critical tap at 70, 71, 72, 74, 75), that is the landing, not a plate.
# 75-75.5: the guide stays over 11-16 to its last flick; the draft's line slants down onto the tune's
# critical tap at 5-11, which is the other hand's: the line ends in the air there.
e.line(75, 11, 75.5)
e.kind(75.5, 6, 'CHR')
for l in [l for l in e.c.lines if e.t(68) <= l.points[0][0] <= e.t(75)]:
    t0, cell, w = l.points[0][:3]; t1 = l.points[-1][0]; h = l.points[0][3]
    lands = any(n.tick == t1 and n.cell < cell + w and cell < n.cell + n.width for n in e.c.notes)
    flicks = sorted({n.tick for n in pjsk.notes if n.trace and n.flick == 'U' and t0 < n.tick <= t1 - lands and abs(n.cell + n.width / 2 - cell - w / 2) <= 1.5})
    assert len(flicks) >= 7, (t0, flicks)
    e.clear((t0 + 1) / 384, (t1 + 1) / 384, ('FLK',), keys=(cell, cell + w))
    for t in flicks: e.c.crushes.append(Crush(t, cell, w, h, 1, cell, w, h, 38400, 'NON'))
save(e, 554, 33)
