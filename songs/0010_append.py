"""ハッピーシンセサイザ APPEND"""
from song import *
from c2s import RES
from draft import span
e = start()
pjsk = load_pjsk(sys.argv[1])
longs = [l for l in pjsk.longs if l.kind != 'GUIDE']


def rejoin(m, key, pieces):
    """The PJSK long note with its head at (m, key) and the `pieces` that go on from it (each
    starting with no head within 3 ticks of the last one's unjudged end): one SLIDE as PJSK draws
    it, a visible node where each piece starts. The draft's long notes for them go."""
    t = e.t(m)
    chain = [next(l for l in longs if abs(l.tick - t) <= 2 and l.points[0][1] <= key < l.points[0][1] + l.points[0][2])]
    for _ in range(pieces):
        a = chain[-1]
        nxt = [l for l in longs if not l.head and 0 < l.tick - a.last <= 3]
        assert len(nxt) == 1 and not a.end, (m, key, len(nxt))
        chain.append(nxt[0])
    pts = []
    for k, l in enumerate(chain):
        drafted = e.long(l.tick / RES, span(*l.points[0][1:3])[0], slack=3)
        if k == 0: ex = drafted.ex
        air = drafted.air
        e.c.longs.remove(drafted)
        for j, p in enumerate(l.points):
            shown = True if j == 0 else False if j == len(l.points) - 1 else p[3]
            pts.append((p[0], *span(p[1], p[2]), shown))
    pts[-1] = (*pts[-1][:3], True)
    e.c.longs.append(Long('SLD', pts, ex=ex, air=air))


# 0-0.5: the song opens at 10000x scroll: a tap on all four lanes, then thin guides up each lane to a
# trace on three of them at 0.5 while short holds light the lanes up one by one every 1/12 (a
# synthesizer's keys). The draft makes three of the guides HOLDs held the whole half bar, with the
# short holds' heads struck on the very keys held. PJSK judges none of the guides: the four heads are a
# chord of TAPs, the guides are drawn (as the scroll does, they fill the screen while the keys light
# up), and the traces at 0.5 are FLKs beside the last short hold's end.
for key in (0, 8, 12): e.unhold(0, key, 'TAP', end='FLK')
for key in (0, 8, 12): e.note(0.5, key).flick = 'L' if key < 8 else 'R'
for x in (2, 6, 10, 14): e.draw((1 / RES, x), (0.5, x))
# 17-19, 19-20, 65-66: one long note made of pieces that step a lane-group aside every beat (65: every
# 1/8, a wide critical trace on each step), no piece but the first with a judged head. The draft gives
# every piece a head to strike; PJSK's finger stays down and steps across: one SLIDE with a 2-tick
# step at each join (as 0187 56). 65.5: it then opens to the full width and lifts (AIR, as PJSK).
rejoin(17, 4, 7)
rejoin(19, 8, 3)
rejoin(65, 11, 4)
# 30, 34: two arcs bulging one way, then two the other way; the 4-lane piece goes on from the other
# edge, the 5-lane one from where it was. The draft keeps the 5-lane one a SLIDE and gives the other
# piece an ExTAP head; a slide is held by whichever hand covers it, so the hands get through either
# way (hands.py: one palm over both on the right until the left one comes back). Left as it is.
# 37, 38, 41, 42, 58, 59, 62, 63: a wide slide held at one side swings across in 0.06 s to the other,
# cut in two halfway (end and head unjudged) with a wide critical trace there. The draft lets go and
# strikes a new ExTAP head a tick later; PJSK's hand only swings: one SLIDE, the trace a node on it.
for m, key in ((37, 1), (38, 10), (41, 10), (42, 1), (58, 10), (59, 1), (62, 1), (63, 10)):
    rejoin(m, key, 1)
# check.py lists the wide taps 1/8 before and after each swing lying over the held slide's side: PJSK's
# own (the other hand strikes them, overlapping the held keys by two).
# 48.583-49: a critical tap with a guide zigzagging left and right every 1/12 (0.157 s), a critical
# trace on each corner, the other hand free. The draft lifts it into an AIR slide with an ACTION on
# every other corner (three traces lost), but the hand starts on a tap and is carried along the floor
# over the traces (as 0127 26.25): a SLIDE from the tap along the zigzag, a node on each trace.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(48 + 7 / 12)]
e.cut(48 + 7 / 12, 2)
e.cut(49, 7)
g = next(l for l in pjsk.longs if l.kind == 'GUIDE' and l.tick == e.t(48 + 7 / 12))
e.c.longs.append(Long('SLD', [(p[0], *span(p[1], p[2]), True) for p in g.points], ex=True))
# 50-50.375, 54-54.375: a pair of sideways flicks (a critical and a plain one side by side, 10 lanes
# together) every 1/8, right and left in turn: each is one hand's, as at 29 and 33, so a hand flicks
# every 1/4. The draft took the pairs by the half of the field (the plain one is centred) and kept only
# the last AIR; they come back as at 29 and 33.
for m, side in ((50, 'R'), (50.125, 'L'), (50.25, 'R'), (54, 'L'), (54.125, 'R'), (54.25, 'L')):
    for key in ((6, 10) if side == 'R' else (2, 8)): e.air(m, key, 'AU' + side)

# 37-42 and 58-62: bring each raised hand back on its next hit after
# the gap.
for m, x, y in ((37.875, 0, 0), (38.875, 11, 11), (41.875, 11, 11), (42.875, 0, 0), (58.875, 11, 7),
                (62.875, 0, 4)):
    e.line(m, x, m+0.125, y)
# 39-43 and 60-64: bring each raised hand back on its next tap after
# the gap.
for m, x, y in ((39.75, 0, 4), (43.75, 11, 8), (60.25, 0, 4), (60.75, 11, 8), (64.25, 11, 8),
                (64.75, 0, 5)):
    e.line(m, x, m+0.125, y)
save(e, 10, 29)
