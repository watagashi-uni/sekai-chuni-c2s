"""おぎゃりないざー MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# 4.5 and 36.5: the second tap starts the other hand's sweep while
# the first reaches its last trace. Give both their own heads and lift
# on the second release. At 14 and 37-39 the same motion uses steps
# 61 ms apart. Follow their overlapping keys in a single stroke each.
def sweep(m, length, air=''):
    a, b = e.t(m), e.t(m + length)
    ns = [n for n in source.notes if (n.tick == a and not n.trace) or (a < n.tick <= b and n.trace)]
    assert ns[0].tick == a and ns[-1].tick == b
    e.slide(*[(n.tick/384, *span(n.cell, n.width), n.tick in (a, b)) for n in ns], air=air)


for m, key, way in ((4.5, 1, 'AIR'), (36.5, 1, 'AUR')):
    e.drop(m, key)
    assert e.clear(m + .25, m + .26) == 1
    sweep(m, .25)
    sweep(m + .25, .25, way)
for m in (14, 14.25, 37.5, 37.75, 38.5, 38.75):
    e.clear(m, m + .25)
    e.clear(m + .25, m + .26, ('FLK',))
    sweep(m, .25, 'AUL' if m == 37.75 else '')

# 8.25: the paired holds continue into a headless exchange at the
# scroll jump. Keep all sixteen swaps, with no restrike at 8.5.
for x in (1, 12):
    h = e.long(8.25, x)
    l = e.long(8.5, x)
    l.points.insert(0, h.points[0])
    e.c.longs.remove(h)

# 12.625 and 100: leave the taps over the full-width strips in place.
# 17-23: one hand flicks twice 245 ms apart. Keep its last lift.
# 39: both hands alternate on the fast roll between widening hits.
# Lift only at the end, keeping each critical tap.
# 49.5-50: the three broad flicks alternate right, left, right.
e.air(49.5, 8, 'AUR')
e.air(49.75, 8, 'AUL')
# 51: right at 51 and 51.417, left at 51.167 and 51.75. Keep the
# intervening taps down so each hand has time for its next lift.
e.air(51, 8, 'AUR')
e.air(51 + 5/12, 8, 'AUR')
e.air(51.5, 5, '')
# 54.25: the middle tap lifts with the left. The right has the hold.
e.air(54.25, 8)

# 59.625-60.875: both traces in each pair travel towards the centre.
for m, way in ((59.625, 'R'), (60, 'L'), (60.375, 'R'), (60.75, 'L')):
    for n in e.c.notes:
        if e.t(m) < n.tick <= e.t(m + .125) and n.kind == 'FLK':
            n.flick = way

# 125-127.5: keep each widening hold. At 127.5 the left stays down
# through the plain traces while the right lifts. At 128 both sides
# flick up independently. The six plain traces at 128 + 1, 3 and 5
# twenty-fourths are between up strokes on those same held AIR lines.
# Only the actual up traces get plates. End each line on its last
# flick. At 129 the outer five keys leave the chord 235 ms later clear.
e.drop(127.5, 1)
e.clear(127.5, 129.01, ('FLK',))
e.hold(127.5, 128, 0, 8, ex=True)
e.add('CHR', 127.5, 8, 8)
e.line(127.5, 12, 128.625)
e.line(128, 3, 129)
e.action_span(129, 0, 5)
for n in source.notes:
    if n.trace and n.flick == 'U' and e.t(127.5) < n.tick < e.t(129):
        x = 8 if n.tick < e.t(128) or n.cell >= 8 else 0
        if x == 0 and n.tick == e.t(128) or x == 8 and n.tick == e.t(128.625):
            continue
        e.plates((n.tick/384, x, 8, 5))

# 129.25-130.375: lift the right edge, then the centre with the left.
# Keep the left down at 129.625 and use the right on the next chord.
# Both hands are then ready for the final outward pair.
e.air(129.25, 13, 'AUR')
e.air(129.625, 2, '')
e.air(129.75, 8, 'AUR')

# 107.5: the free hand sweeps four traces into the returning curve.
# Keep the other hand on its stepped slide all the way through.
e.swipe(107.5, 1, 'R')
e.long(107.75, 6).ex = True

# 11 and 114: open out from the paired lifts to the next chord.
for m, x, y in ((11, 0, 0), (11, 8, 12), (114.75, 4, 0), (114.75, 8, 12)):
    e.line(m, x, m+0.25, y)
# 17, 19 and 20: sustain the flicks over the ground notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((17.75, 0, 0), (19.75, 12, 8), (20.25, 12, 12)):
    e.line(m, x, m+0.375, y)
# 19-20 and 76-84: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((19.25, 12, 8), (20.75, 12, 12), (76.75, 11, 11), (79.75, 0, 0), (80.75, 11, 12),
                (84.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 76-81 and 86: bring each raised hand back on its next hit after the
# gap.
for m, x, y in ((76.25, 11, 8), (78.25, 0, 0), (81.75, 0, 0), (86.25, 11, 8)):
    e.line(m, x, m+0.25, y)
# 78 and 86: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x, y in ((78.75, 0, 0), (86.75, 11, 8)):
    e.line(m, x, m+0.25, y)
# 82: keep the right hand up from the slide release to the next slide
# while the left follows the long note.
e.line(82.25, 11, 82.5, 11)

# 59.875-61: each pair of inward strokes ends under the next hit. Let
# the four gold attacks grow from eight keys to the full-width up.
for m, x in ((59.875, 4), (60.25, 3), (60.625, 1), (61, 0)): e.kind(m, x, 'CHR')
save(e, 486, 34)
