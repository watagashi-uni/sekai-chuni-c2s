"""ドレミファロンド APPEND"""
from song import *
from draft import path, span, stroke
e = start()
pjsk = load_pjsk(sys.argv[1])
# 16.75: the wide centre trace spans the inner edges of both
# opening slides. Both hands are already on it at the release.
e.cut(16.75, 7)
# 1.25, 1.75: adjacent narrow traces alternate every 1/48 before
# flicking up. The draft rubs one column six times beside an invented
# stationary hold on the other. Follow the actual back-and-forth
# under one palm all the way to the lift.
for m, key in ((1.25, 8), (1.75, 5)):
    run = [n for n in pjsk.notes if n.trace and e.t(m) <= n.tick <= e.t(m + .25)]
    assert len(run) == 13
    e.drop(m + 1/48, key)
    assert e.clear(m, m + .26, ('FLK',)) == 7
    e.slide(*((n.tick/384, *span(n.cell, n.width), n in (run[0], run[-1]))
              for n in run), ex=True, air='AIR')
# 2.25: three wide traces sweep right. Lift both hands on the pair
# of upward traces at 2.5. At 8 the right hand swipes left three
# times while the other hand flicks up-left.
for n in e.c.notes:
    if n.kind != 'FLK':
        continue
    if e.t(2.25) <= n.tick < e.t(2.5):
        n.flick = 'R'
    if n.tick == e.t(2.5):
        n.kind, n.flick, n.air = 'CHR', '', 'AIR'
    if e.t(8) < n.tick < e.t(8.6):
        n.flick = 'L'
# 11.5: six pairs of short strokes converge over the wobbling
# full-width strip. At 49 the six unjudged marks echo the previous
# rhythm. Draw both groups as trails with no added taps.
for g in pjsk.longs:
    if g.kind == 'GUIDE' or g.head or g.end:
        continue
    if e.t(11.5) < g.tick < e.t(11.75) or e.t(49) <= g.tick < e.t(49.5):
        a, b = g.points
        e.c.crushes.append(stroke(a[0], a[1]+a[2]/2, b[0], b[1]+b[2]/2,
                                  'BLK' if g.tick < e.t(12) else 'YEL'))
# 11.75: the upward trace is the full-width lift. 13-14: the
# outside traces are entirely inside the unjudged ends despite
# their different widths. Release while hitting the adjacent tap.
e.cut(11.75, 7)
e.long(11.75, 7, end=True).air = 'AIR'
for m, key in ((13.25, 12), (13.75, 0), (14.25, 9), (14.75, 5)):
    e.cut(m, key)
# 24-25.5: the narrow critical trace in each outward swipe is part
# of the rub. A separate two-key tap 0.03 s after the head is too soon.
for m, key, way in ((24,11,'R'), (24.5,3,'L'), (25,11,'R'), (25.25,3,'L'), (25.5,11,'R')):
    n = e.note(m + 1/64, key, ('TAP',))
    n.kind, n.flick = 'FLK', way
# 26, 34.5-35.5, 50-52 and 61: same-size critical traces on
# unjudged releases end the strips. Keep all interior pulses.
ends = {l.points[-1][:3] for l in pjsk.longs if l.kind != 'GUIDE' and not l.end}
for n in pjsk.notes:
    if n.trace and n.crit and not n.flick and (n.tick, n.cell, n.width) in ends:
        e.cut(n.tick/384, span(n.cell, n.width)[0])
# 45: each full-width critical tap is covered by upward traces.
# One full-width lift per beat, with no clipped taps underneath.
for i in range(4):
    m = 45 + i/4
    e.clear(m, m + 1/384)
    e.add('CHR', m, 0, 16, air='AIR')
# 48: two triples run right. The last guide starts on a plain trace
# and turns on the floor before flicking out, mirroring 49.5.
for n in e.c.notes:
    if e.t(48) <= n.tick < e.t(48.5) and n.kind == 'FLK':
        n.flick = 'R'
line, = e.c.lines
assert line.points[0][0] == e.t(48.5)
e.c.lines.remove(line)
e.cut(48.5, 1)
e.cut(48.75, 1)
g, = [l for l in pjsk.longs if l.kind == 'GUIDE' and l.tick == e.t(48.5)]
e.c.longs.append(Long('SLD', path(g), ex=True, air='AUL'))
e.long(49.5, 14).ex = True
# 51: the critical tap feeds both halves of the fork. 53-59:
# use the matching critical taps as yellow heads. Where the
# preceding arc keeps going alongside, preserve its whole width.
for m, key in ((51, 6), (53.5, 4), (54.5, 8), (55.5, 4),
               (57.5, 6), (58.5, 5), (59.5, 6)):
    e.cut(m, key)
    for l in e.c.longs:
        t, x, w, _ = l.points[0]
        if t == e.t(m) and x <= key < x + w:
            l.ex = True

# 63.75: sweep all three two-key traces to the right.
# The final one gives the direction of the entire 60 ms run.
for x in (3, 7):
    e.flick(63.75 + (x-7)/256, x, 'R')

# 2, 60 and 63: hold both lifts up to the next chord.
for m, x, y in ((2.5, 0, 1), (2.5, 8, 9), (60.5, 0, 0), (60.5, 9, 9), (63, 0, 4), (63, 8, 8)):
    e.line(m, x, m+0.25, y)
# 9: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(9, 8, 9.25, 8)
# 15 and 33: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((15, 0, 4), (15.5, 11, 8), (33.75, 0, 0)):
    e.line(m, x, m+1/6, y)
# 16 and 56: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((16.25, 9, 8), (56.5, 0, 0)):
    e.line(m, x, m+1/6, y)
# 35: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(35.5, 0, 35.75, 1)
# 43: keep the right hand up from the slide release to the next slide
# while the left follows the long note.
e.line(43, 8, 43.25, 8)
save(e, 603, 26)
