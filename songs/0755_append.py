"""初音狂奏曲第01番「彗惺」 APPEND"""
from song import *
from c2s import RES
e = start()


def at(m, cell, w):
    """The long note whose head is at m on exactly these keys."""
    t = e.t(m)
    found = [l for l in e.c.longs if abs(l.tick - t) <= 2 and l.points[0][1:3] == (cell, w)]
    if not found: raise LookupError(f'no long note at {m} on {cell}+{w}')
    return found[0]


def head(l):
    """The note a long note's head lies under (same tick, same keys) is that head: the critical TAP
    PJSK puts on a slide whose own head is not judged. One ExTAP head instead of two notes."""
    t, a, w = l.points[0][:3]
    on = [n for n in e.c.notes if n.tick == t and n.kind in ('TAP', 'CHR') and n.cell < a + w and a < n.cell + n.width]
    if not on: raise LookupError(f'no note on the head at {t / RES}')
    for n in on: e.c.notes.remove(n)
    if any(n.kind == 'CHR' for n in on): l.ex = True
    return l


def straight(l, shown=False):
    """A long note that shakes or pulses on its way: an effect, kept as PJSK draws it."""
    return l


def gone(l, color='GRY'):
    """Takes a long note away and draws its middle line instead."""
    e.c.longs.remove(l)
    e.draw(*((t / RES + e.off, c + w / 2) for t, c, w, *_ in l.points), color=color)


def end(m, key):
    """A critical trace (or a trace that flicks up, as the AIR) on the end of a long note: the end itself.
    (None where the draft has made it a node of a SLIDE through the run after it.)"""
    try: n = e.note(m, key, ('CHR', 'FLK', 'TAP'))
    except LookupError: return None
    e.c.notes.remove(n)
    return n


# 7, 7.5, 8: a critical TAP on a slide whose head is not judged: the ExTAP head.
for m, keys in ((7, (0, 12)), (7.5, (0, 12)), (8, (0, 12))):
    for k in keys: head(e.long(m, k))
# 8.5, 8.75: two slides whose width swells and shrinks four times in a quarter: an effect. Straight.
for m, k in ((8.5, 12), (8.75, 4)): straight(e.long(m, k))
# 14-15: each quarter a zero-length HOLD (the judged head) under two copies of the same slide, the
# hands taking turns at sweeping from right to left. One slide each, the head on it; the critical
# trace that flicks up at 14.5 is the end the AIR line rises from, the one at 15 a plain end.
for m, k in ((14, 12), (14.25, 11), (14.5, 9), (14.75, 8)):
    twins = [l for l in e.c.longs if l.tick == e.t(m) and l.points[0][1] <= k < l.points[0][1] + l.points[0][2]]
    assert len(twins) == 2, (m, len(twins))
    e.c.longs.remove(twins[1])
    head(twins[0])
end(14.5, 4); next(l for l in e.c.lines if l.points[0][0] == e.t(14.5)).target = 'SLD'
end(15, 1)
# 20.5-21: 1/8 slides that stay in place, each with a one-tick flash across the field: HOLDs.
for m, keys in ((20.5, (5,)), (20.625, (9,)), (20.75, (5, 13)), (20.875, (1, 9))):
    for k in keys: straight(e.long(m, k))
# 22-23: as at 14, twin slides on zero-length HOLDs, here in place and pulsing: one HOLD each. The
# trace that flicks up at the end of the last (23) is its AIR.
for m, k in ((22, 5), (22.25, 9), (22.5, 2), (22.75, 12)):
    twins = [l for l in e.c.longs if l.tick == e.t(m) and l.points[0][1] <= k < l.points[0][1] + l.points[0][2]]
    assert len(twins) == 2, (m, len(twins))
    e.c.longs.remove(twins[1])
    straight(head(twins[0]))
end(23, 12); e.long(22.75, 12).air = 'AIR'
# 23-24.75: the right hand holds the slide at the edge while the left hand plays 1/12 triplets. Three
# more slides with heads PJSK does not judge swoop in from the left on those triplets, lie on the
# held one, and swoop back left at their ends with a flick to the left (24.25, 24.5, 24.75). Held
# in the same place by the same hand, they are the one slide here; their ends are the left hand's
# flicks: a TAP and AUL each where they end.
twin = next(l for l in e.c.longs if l.tick == e.t(23) and l.air == 'AUL')
e.c.longs.remove(twin)
e.drop(23.5, 8); e.drop(24, 4)
for m, cell, w in ((24.25, 0, 8), (24.5, 3, 6), (24.75, 5, 6)): e.add('TAP', m, cell, w, air='AUL')
# 25.25: a critical trace on the end of the slide: the end.
end(25.25, 12)
# 29, 30, 31, 31.5: critical TAP on a headless slide: the ExTAP head.
for m, k in ((29, 3), (30, 12), (31, 3), (31.5, 12)): head(e.long(m, k))
# 33-36: wings: each measure one critical TAP starts a fan of slides from the middle, five or ten of
# them curving out to the edge and ending there one after the other. A picture out of long notes:
# a hand follows the one straight slide of each wing (two at 35, a hand each), the rest are drawn
# (the eight long notes compare.py finds let go).
for m, ends in ((33, ((34, 13),)), (34, ((35, 0),)), (35, ((36, 0), (36, 13)))):
    fan = [l for l in e.c.longs if l.tick == e.t(m) and l.points[0][1:3] == (7, 2)]
    keep = [next(l for l in fan if len(l.points) == 2 and l.last == e.t(m2) and l.points[-1][1] == cell) for m2, cell in ends]
    for l in fan:
        if not any(l is k for k in keep): gone(l)
    for l in keep: l.ex = True
    e.cut(m, 8)
# 41-45: every half measure a full-width critical hit: the slide it starts is gone to one side by
# the next tick, and a trace flicks up from the other side. A slide head where the slide is, and
# the rest of the hit with an AIR (a TAP that flicks up). Where two slides lie one over the other
# (42-44) the one PJSK judges stays. At 43 the flick is where the slide before ends: its AIR.
for m in (41, 41.5, 42, 42.5, 43, 43.5, 44, 44.5):
    t = e.t(m)
    flick = next(n for n in e.c.notes if n.tick == t and n.kind == 'FLK')
    left = flick.cell == 0
    slides = [l for l in e.c.longs if l.tick == t and l.points[0][1:3] == (0, 16)]
    nxt = lambda l: l.points[1][1] + (0 if left else l.points[1][2])
    l = min(slides, key=lambda l: abs(nxt(l) - (flick.cell + flick.width if left else flick.cell)))
    for x in slides:
        if x is not l: e.c.longs.remove(x)
    a = round(l.points[1][1]); b = round(l.points[1][1] + l.points[1][2])
    l.points = [(t, a, b - a, True)] + l.points[2:]
    e.c.notes = [n for n in e.c.notes if not (n.tick == t and n.kind == 'CHR')]    # what was left of the hit
    if m in (41.5, 44.5): l.ex = True    # PJSK's critical TAP over the whole field is this head
    e.c.notes.remove(flick)
    if m == 43: e.long(43, 12, end=True).air = 'AIR'
    else: e.add('CHR', m, 0 if left else b, a if left else 16 - b, air='AIR')
# 45-48.75: a critical TAP with a trace flicking up from (part of) its keys: tap and flick, a CHR
# with an AIR there, a CHR on the rest.
for m in (45, 45.5, 46, 46.5, 47, 47.25, 47.5, 47.75, 48, 48.25, 48.5, 48.75):
    t = e.t(m)
    flick = next(n for n in e.c.notes if n.tick == t and n.kind == 'FLK')
    crit = next(n for n in e.c.notes if n.tick == t and n.kind == 'CHR')
    flick.kind, flick.flick, flick.air = 'CHR', '', 'AIR'
    if m in (45.5, 46.5): crit.cell, crit.width = 11, 5      # it was the whole field
    elif m == 46: crit.cell, crit.width = 0, 5
    elif m != 45: e.c.notes.remove(crit)                    # it was the keys of the flick
# 50: both hands flick up with a guide that holds them up for a quarter, but the scroll leaps there:
# no AIR line, the AIRs alone.
# 51, 110: a critical flick up in the middle and critical traces that run out to both edges 0.03 s
# after it: both hands fling up and out. AUL and AUR on the two halves of the key, the traces are
# that fling (the eight traces compare.py finds nothing for).
for m, a, b in ((51, 5, 11), (110, 4, 12)):
    n = e.note(m, 8); n.cell, n.width, n.air = a, 8 - a, 'AUL'
    e.add('CHR', m, 8, b - 8, air='AUR')
    e.clear(m + .01, m + .04, ('FLK',))
# 51.5, 51.75, 110.5, 110.75: slides that step across in four jumps: an effect, kept. The second of each
# pair has the critical TAP for its head.
head(e.long(51.75, 12)); head(e.long(110.75, 3))
# 52.5, 111.625: two slides from the middle that narrow and open again: straight; the TAPs on their heads are the heads.
for m in (52.5, 111.625):
    for k in (2, 12): straight(head(e.long(m, k)))
# 53.625, 61.875: a trace on the end of a slide, where the run of traces after it starts: a plain end.
end(53.625, 6); end(61.875, 9)
# 59.25: critical TAPs on headless slides. The key before them lies between the two heads: 2 wide, clear of both.
for k in (4, 10): head(e.long(59.25, k))
e.place(59.125, 8, 7, 2)
# 65: a held slide that pulses in the middle of a 1/16 run: an effect, kept.
# 67: a full-width critical flick left with a slide starting on its right half: the right hand
# takes the slide (the critical TAP is its head), the left half flicks.
n = e.note(67, 2); n.width = 8
at(67, 8, 8).ex = True
# 70.25 and 70.75: a tap followed by four same-way traces
# crosses the entire field in 273 ms. Sweep into the free edge.
# The other hand still has the two pulsing strips.
for m, xs, way in ((70.25, (0, 3, 5, 8, 11), 'R'), (70.75, (11, 8, 5, 3, 0), 'L')):
    e.c.lines = [a for a in e.c.lines if a.points[0][0] != e.t(m)]
    e.kind(m, xs[0], 'TAP')
    e.cut(m+.25, xs[-1])
    for i, x in enumerate(xs[1:], 1):
        e.add('FLK', m+i/16, x, 6 if x == 5 else 5, flick=way)
# 73.92: critical traces on the ends of two holds, struck again at 74 as flicks: plain ends.
end(73.9167, 10); end(73.9167, 14)
# 76.5, 77.5, 79.5: one critical TAP and two slides that part from it to both sides and flick up: the
# two heads side by side under it (a hand on both), ExTAP, the TAP gone.
for m, k, (a, b) in ((76.5, 10, (9, 11)), (77.5, 5, (4, 6)), (79.5, 8, (6, 8))):
    e.cut(m, k)
    pair = sorted((l for l in e.c.longs if l.tick == e.t(m)), key=lambda l: l.points[-1][1])
    for l, cell in zip(pair, (a, b)): l.points[0] = (l.tick, cell, 2, True); l.ex = True
# 81.6-83.5: the slides at both edges swell on every half measure: HOLDs. One hand on each, the middle
# for the thumbs. At 81.75 the left hand holds 4-7 and strikes 0-8 beside it, the right holds 9-12 and 13-16.
for k in (14, 1): straight(e.long(81.625 if k > 8 else 81.875, k))
# 89.75, 89.81: a flick right, then left, each with a guide out to its edge and nothing after: an AIR
# line each, ending in the air.
for m, k, m2, cell in ((89.75, 10, 90, 11), (89.8125, 5, 90.0625, 0)):
    e.line(m, k, m2); p = e.c.lines[-1].points; p[-1] = (p[-1][0], cell, *p[-1][2:])
# 91: two slides that cross over and back in place: HOLDs; the critical traces on their ends are the ends.
for k in (5, 9): straight(e.long(91, k))
end(91.25, 5); end(91.25, 9)
# 99.6-105.5: four critical TAPs each start a slide (heads not judged) that opens over the whole field;
# they end one a measure with a flick up, a hand at a time, while the widest is held. The TAPs are
# their heads.
for cell in (0, 4, 8, 12): head(at(99.625, cell, 4))
# 104.5, 105: a slide branches off the middle one and moves a lane over at once, where a TAP is: a
# HOLD from that TAP. The middle one narrows to 2 keys so the three lie side by side.
for m, k, cell in ((104.5, 5, 4), (105, 10, 9)):
    e.cut(m, k); e.drop(m, 8); e.hold(m, 106, cell, 3)
mid = next(l for l in e.c.longs if l.tick == e.t(99.625) and l.points[0][2] == 16)
assert mid.last == e.t(105.5)
mid.points = [(t, c, 2 if t >= e.t(104.25) else w, s) for t, c, w, s in mid.points]
# 106-108: three slides that open out until they lie over each other, with the keys between struck on
# them: each hand holds its edge and the middle slide under it, and plays its half (check.py's
# three hands at 106.25 and 107.5).
# 117: both slides jump left, flash across the field and jump right.
# The free hand plays the taps, switching sides at the flash. Keep both paths
# and both outward ends so the transfer needs no extra head halfway through.
# 123: critical TAPs with critical traces flicking up from the same keys: a CHR and AIR each.
for k in (4, 10):
    n = e.note(123, k, ('FLK',)); n.kind, n.flick, n.air = 'CHR', '', 'AIR'
e.c.notes = [n for n in e.c.notes if not (n.tick == e.t(123) and n.kind == 'CHR' and n.width == 1)]
# 126-129.75: a hand holds a slide that widens over three quarters of the field; three branches leave
# it, heads not judged, and reach the other side where they end, two with a flick. The other hand
# strikes those ends (TAP, with AUR/AUL for the flicks); the branches are drawn.
head(e.long(126, 1)); head(e.long(128, 13))
straight(e.long(126.5, 12))
for m, cell, w, air in ((127, 9, 4, 'AUR'), (127.25, 11, 4, ''), (127.5, 12, 4, 'AUR'), (129, 3, 4, 'AUL'), (129.25, 1, 4, ''), (129.5, 0, 4, 'AUL')):
    l = next(l for l in e.c.longs if l.tick == e.t(m) and l.points[0][1:3] == ((0, 4) if m < 128 else (12, 4)))
    gone(l)
    e.add('TAP', l.last / RES, cell, w, air=air)
# 134-136: two slides from the halves that cross to the far edges, then widen over the field and
# shake there until both end flicking outwards. The crossing stays (the hands swap slides where
# they meet in the middle) and so does the shaking. The critical TAPs are their heads.
for k, path, air in ((3, ((134, 0, 8), (134.625, 13, 3, False), (135.5, 1, 15, False), (136, 8, 8)), 'AUR'),
                     (12, ((134, 8, 8), (134.625, 0, 3, False), (135.5, 0, 15, False), (136, 0, 8)), 'AUL')):
    l = head(e.long(134, k)); l.air = air
# 109.47-109.5: the scroll stands nearly still for half a measure and then leaps at 16x; in the leap two
# long notes with neither head nor end flash across the field. Nothing to play, so the draft drops them:
# drawn as trails, so the flash still comes with the leap.
flash = [l for l in load_pjsk(sys.argv[1]).longs if e.t(109.47) <= l.tick <= e.t(109.49) and not l.head and not l.end]
assert len(flash) == 2
for l in flash:   # a narrow one by its middle, the one that sweeps the field by both edges
    if max(q[2] for q in l.points) <= 2: e.draw(*((q[0] / RES, q[1] + q[2] / 2) for q in l.points))
    else:
        for side in (0, 1): e.draw(*((q[0] / RES, q[1] + side * q[2]) for q in l.points))

# 62: brush left on all three steps. At 74 the left hand
# moves right off its gold key while the right one lifts.
e.flow(62.375, 62.5)
e.flow(74, 74.03125)

# 85.375: three guides rise in order from the gold pickup
# to the right. Brush through the last narrow trace.
e.flick(85+26/64, 11, 'R')

# 8 and 70: carry the left-hand flicks to the next hits while the right
# hand takes the long notes.
for m, x, y in ((8.5, 0, 3), (70, 3, 0)):
    e.line(m, x, m+0.25, y)

# 121.5625: the right hand swipes through the next four-key tap while
# the left lifts. Keep that returning hit separate.
e.kind(121.562, 8, 'CHR')
save(e, 755, 37)
