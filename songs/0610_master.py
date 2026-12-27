"""Polar Star MASTER"""
from song import *
from draft import path, span
e = start()
source = load_pjsk(sys.argv[1])

# m5: the left flick follows the narrowing slide while the
# other hand taps on the right. Keep it on the ground.
e.cut(5, 6)

# m21-22 and 25-26: each centre hit opens into two curves,
# meeting in the middle and immediately opening again. There
# are just 14 ms from each up to the next trace. Carry both
# hands on the ground through the real outward flicks and
# lift outwards on the final pair. Keep every eased branch.
for m, start, width in ((21, 4, 4), (25, 3, 5)):
    a = e.t(m)
    e.c.longs = [l for l in e.c.longs if not a < l.tick < e.t(m+1)]
    e.cut(m, 7)
    e.clear(m+1.5, m+1.53, ('FLK',))
    for side in (0, 1):
        pts = [(a, start+side*width, width, True)]
        for dt in (0, 144, 288):
            t = a + dt
            mid = sorted(span(n.cell, n.width) for n in source.notes if n.tick == t+4)
            pts.append((t+4, *mid[side], False))
            pair = sorted((l for l in source.longs if l.tick == t+8),
                          key=lambda l: l.points[0][1])
            pts.extend(path(pair[side]))
        for d in (4, 8):
            t = e.t(m+1.5) + d
            end = sorted(span(n.cell, n.width) for n in source.notes if n.tick == t)
            pts.append((t, *end[side], d == 8))
        e.c.longs.append(Long('SLD', pts, ex=True, air=('AUL', 'AUR')[side]))

# m23-24 and 27-28: the separate side flicks here have only
# two scattered traces each. Leave both FLKs with the original AIR.

# m32: the headless half shares an
# attack. The full-width right flick at m35 leaves one hand on
# the broad slide. The other sweeps back and forth in 24ths
# (56 ms a step), pausing in place at the reversals.
for l in e.c.longs:
    if l.tick == e.t(32) and l.points[-1][1] == 0:
        l.ex = True
e.long(35, 5).ex = True
e.drop(36 + 13/24, 2)
e.clear(35.5, 36.84)
e.slide(*[(n.tick/384, *span(n.cell, n.width), n.tick in (e.t(35.5), e.t(36 + 5/6)))
          for n in source.notes if e.t(35.5) <= n.tick <= e.t(36 + 5/6) and n.trace],
        ex=True, air='AUR')

# m44.5 and 52.5: the headless fan already shares an attack
# with the middle slide. m45 and 53: both final outward traces
# land four ticks after the unjudged ends. Lift on those traces.
# Keep the left edge down into the fan at 52.5 and lift at 52.75.
e.long(52.5, 2, end=True).air = ''
for m in (45, 53):
    for x, side in ((0, 'AUL'), (12, 'AUR')):
        l = e.long(m, x)
        e.cut(m+.25, x)
        l.points.append((e.t(m+.25), x, 4, True))
        l.air = side

# m46 and 54: each wide gold hit feeds one outside swipe
# and the opposite short curve. Give each hand its part of
# the attack and keep the guide tip four ticks later.
for m in (46, 54):
    for dt, x, w, head, tip, size in ((0, 4, 4, 9, 0, 5),
                                      (.25, 9, 4, 6, 12, 4),
                                      (.5, 1, 4, 7, 0, 3)):
        beat = m + dt
        n = e.note(beat, 7)
        n.cell, n.width = x, w
        l = e.long(beat, head)
        l.ex = True
        if dt in (.25, .5):
            t, cell, width, _ = l.points[0]
            l.points[:1] = [(t, 3 if dt == .25 else 5, 6 if dt == .25 else 10, True),
                            (t+2, cell, width, False)]
        e.add('FLK', beat+1/96, tip, size)
        e.note(beat+1/96, tip).flick = 'R' if tip else 'L'

# m46.75: the left portion starts the last slide, the right
# lifts. m54.75: split the gold hit on the pair of up traces.
e.clear(46.75, 46.76)
l = e.long(46.75, 6)
l.points[:1] = [(e.t(46.75), 0, 11, True), (e.t(46.75)+2, 3, 8, False)]
l.ex = True
e.add('CHR', 46.75, 11, 5, air='AIR')
e.clear(54.75, 54.76)
for x in (0, 8):
    e.add('CHR', 54.75, x, 8, air='AIR')

# m63: stay down through the alternating full and narrow hits.
# m65.5: both hands sweep onto two moving heads in 28 ms.
# No time for an up before the two FLKs. Protect both heads,
# leaving the entire closing expansion and contraction intact.
e.air(63, 7, '')
e.long(65.5, 7, end=True).air = ''
for x in (1, 14):
    e.long(65.5 + 1/48, x).ex = True

# 40 and 48: gold keys send a pair of traces outwards.
# The narrow one comes first, then last, in both phrases.
for m, x, way in ((40, 3, 'L'), (48, 11, 'R')):
    e.flick(m+9/64, x, way)
    e.flick(m+26/64, x, way)

# 17: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(17.25, 8, 17.5, 12)
# 43, 44 and 51: sustain the slide releases over the long notes on the
# other side. Land on the next slide for that hand.
for m, x in ((43, 11), (43.375, 11), (43.75, 11), (44.125, 11), (51, 0), (51.375, 0)):
    e.line(m, x, m+0.25, x)
# 44 and 52: open out from the paired slide releases to the next chord.
for m in (44.75, 52.75):
    e.line(m, 0, m+0.25, 0)
    e.line(m, 8, m+0.25, 12)
save(e, 610, 31)
