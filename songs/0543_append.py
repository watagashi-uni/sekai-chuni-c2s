"""生命性シンドロウム APPEND"""
from song import *
from draft import path
e = start()
# 30.25-36.25: one strip opens across the field. The other hand
# follows two mirrored guides, with a fresh gold hit at 33.5.
# Keep the width constant through each wave, using the guide's
# easing between eighths. The 44 traces have no flicks.
strip = next(g for g in e.source.longs if g.tick == e.t(30.25) and g.kind == 'SLD')
e.long(30.25, 8).points = path(strip)
e.clear(30.8, 36.26, ('FLK',))
for m, x, step in ((30.75, 11, -3), (33.5, 0, 3)):
    g = next(g for g in e.source.longs if g.tick == e.t(m) and g.kind == 'GUIDE')
    e.cut(m, x)
    points = [(e.t(m + i/8), x + step * (2 - abs(i % 4 - 2)), 5, True) for i in range(23)]
    e.c.longs.append(Long('SLD', path(Long('SLD', points, ease=g.ease[:22])), ex=True))
# 40.69-42.25: a slide that narrows, with traces all the way up it, 1/32 apart: a picture on what is
# held. One smooth slide, and the traces drawn on it.
l = e.long(40.6875, 8); l.points = [l.points[0], (l.tick + 2, 0, 16, False), l.points[-1]]
for a, n, half in ((15636, 9, 16/3), (15744, 13, 4), (15900, 12, 8/3), (16044, 15, 4/3)):
    for i in range(n): e.draw(((a + 12*i)/384, 8 - half), ((a + 12*i)/384, 8 + half), color='BLK')
# 62.25-65.75: the guides over the whole field are its lanes, not four arms in the air: the stairs under
# them, 0.09 s a key, ask for both hands. Flicks as they are, and lines between the lanes.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(62.25)]
for key, air in ((1, 'AUL'), (5, 'AIR'), (9, 'AIR'), (14, 'AUR')): e.air(62.25, key, air)
for key in (5, 9): e.kind(62.25, key, 'TAP')
for x in (3, 5, 8, 11, 13): e.draw((62.25, x), (65.75, x))
# 106.75, 108.75, 110.75: two holds a beat, and each time the critical one goes on where one of the two
# was: struck again (PJSK has a critical tap on the seam). The draft joined it to the one before.
for m in (106.75, 108.75, 110.75):
    e.drop(m, 4); e.drop(m + .25, 8)
    e.hold(m, m + .25, 4, 4); e.hold(m + .25, m + .5, 8, 4)
    for a, cell in ((.25, 4), (.5, 8), (.75, 8)): e.cut(m + a, cell); e.hold(m + a, m + a + .25, cell, 4, ex=True)
# 29: leftward runs land on three distinct short holds. Keep
# the seven flicks after each gold tap so the hand can sweep into
# the next hold without a second release on the same keys.
for m in (29, 29.25, 29.5): e.swipe(m, 13, 'L', head='CHR')
# 47.75-48.5: four quick fans open to alternating sides. The
# hand that tapped the half-width key flicks out to the far edge.
for m in (47.75, 48.25): e.swipe(m, 1, 'R', head='CHR')
for m in (48, 48.5): e.swipe(m, 13, 'L', head='CHR')

# 12.78125 and 28.75: the trace run crosses from the released
# left strips, then the next one leaves a gold tap in reverse.
e.swipe(12.78125, 3, 'R')
e.swipe(28.75, 7, 'L', head='CHR')
# 101.75-102.25: each of the four new gold taps sends eight
# traces to the right. Do not hold through the next pickup.
for i in range(4): e.swipe(101.75 + i/8, 3, 'R', head='CHR')

# 22: hold both lifts up to the next chord.
for m, x, y in ((22, 0, 4), (22, 11, 8), (22.625, 0, 1), (22.625, 11, 12)):
    e.line(m, x, m+0.25, y)
save(e, 543, 37)
