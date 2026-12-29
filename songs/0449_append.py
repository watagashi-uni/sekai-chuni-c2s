"""MarbleBlue. APPEND"""
from song import *
e = start()
# 13.75, 33.25, 87, 103, 123: the original hits and slide
# releases lift on their own. Keep the stacks off those keys.
# the flick over the whole width and the guide that blooms from it: the arm goes with it
e.line(16, 12, 17, 15)
# m25-29: keep the three original paths and all seven short
# holds from the playtested exchange. Swipe through the gap
# between holds, clear of both tips. At the last exchange the
# middle and side notes lift together with the same hand.
for m, cell, side in ((25.770833, 0, 'R'), (26.020833, 7, 'L'),
                      (26.395833, 0, 'R'), (26.770833, 7, 'L'),
                      (28.020833, 7, 'R'), (28.395833, 13, 'L'),
                      (28.770833, 7, 'R')):
    h = e.long(m, cell)
    h.ex = True
    if h.last in (e.t(27.125), e.t(29.125)):
        h.air = 'AU' + side
    else:
        e.add('FLK', h.last/384, 3 if m < 28 else 9, 4, flick=side)

# m25.76: the outer slide turns directly into the long right
# hold four ticks later. Follow that flick over to the edge
# instead of reattacking the hold. Keep the left pickup at 27.78.
a = e.long(25+292/384, 9, end=True)
b = e.long(25+296/384, 13)
a.points.extend(b.points)
a.air = b.air
e.c.longs.remove(b)
e.long(27.78125, 0).ex = True
# the last pair before an empty bar
for k, a in ((1, 'AUL'), (14, 'AUR')): e.kind(33.25, k, 'CHR'); e.air(33.25, k, a)
# 34-39: the narrow gold traces zigzag beside the expanding
# slide at 76 ms a step. Keep both hands down through the two
# turns. The matching figure at 38-39 has no guide. Leave the
# other hand's edge taps at the half measures intact.
e.c.lines = [l for l in e.c.lines if not e.t(34) <= l.points[0][0] < e.t(38)]
for m in (34.25, 35.25, 36.25, 37.125, 38.25, 39.25):
    xs = (6, 9, 12, 9, 6) if m == 37.125 else (2, 5, 8, 5, 2, 0, 2, 5)
    if int(m) in (35, 39):
        xs = tuple(14-x for x in xs)
    e.clear(m, m+len(xs)/16, ('TAP', 'CHR'), (0, 12) if xs[0] == 2 else (4, 16))
    e.glide(2, *((m+i/16, x) for i, x in enumerate(xs)), ex=True)
# 40.375: a flick along a slide that runs into the long one held: a swipe, no lift
for t, k, k2, f in ((144, 3, 5, 7), (240, 1, 4, 6), (336, 0, 3, 4)):
    for key in (k, k2): e.air(40+t/384, key, '')
    e.drop(40+(t+4)/384, k2); e.add('FLK', 40+(t+8)/384, f, 4, flick='R')
l = e.long(40, 14); l.points[-1] = (e.t(41.75), *l.points[-1][1:]); l.air = 'AIR'
# 41.3: narrow keys that creep across at a key in 0.06 s: the hand slides with them
e.clear(41.3, 41.8, keys=(5, 16)); e.slide((41.3125, 5, 2), (41.5, 9, 2), (41.75, 14, 2), ex=True)
# 43.5: the stair reaches a trace, then goes out and back on
# the floor. Keep the two right holds through the whole turn.
for m, x in ((43.5, 0), (43.6875, 6), (43.875, 0)):
    e.cut(m, x)
e.slide((43.5, 0, 2), (43.6875, 6, 2), (43.875, 0, 2), ex=True)
# 69.25: five unjudged tips meet before the speed jump. Only
# the two outlines run through the gap. Both hands return at 70.
# 70: every hit is a pair: one hand goes round, the other stays on the middle. Critical traces: ExTAPs.
for n in e.c.notes:
    if e.t(70) <= n.tick < e.t(71.5) and n.kind == 'TAP' and 6 <= n.cell + n.width/2 < 10: n.kind = 'CHR'
# 80, 81: traces that keep beside a slide, on both sides: slides of their own
e.clear(80.2, 80.95, ('TAP',))
for a in (0, 8): e.slide(*((80+t/384, a+c, 2, t in (96, 192, 288, 352)) for t, c in ((96, 5), (192, 1), (288, 5), (352, 2))))
e.clear(81.2, 81.55, ('TAP',), (4, 12)); e.slide((81.25, 5, 2), (81.5, 9, 2))
e.place(81+264/384, 6, 5, 2); e.place(81+336/384, 8, 9, 2)
# 86: two pairs of stationary traces are already the pauses of the arc.
# Play the arc once, without new HOLD heads under the same fingers.
for m, key in ((86.5, 9), (86.875, 0)): e.drop(m, key)
e.clear(86.2, 86.95, ('TAP',), (0, 12))
e.slide((86.25, 1, 2), (86+144/384, 6, 2, False), (86.5, 9, 2), (86+216/384, 9, 2), (86+264/384, 6, 2, False), (86+312/384, 1, 2, False), (86+336/384, 0, 2, False), (86+360/384, 0, 2))
# 92: four slides from one place; the two at the edges would hold both hands while 93 is played
e.drop(94, 14, end=True); e.drop(94, 1, end=True)
for k in (4, 11): e.long(92.75, k, end=True).air = 'AIR'   # without those two the hands are free to lift
# 87: the left flick and the right slide release lift together.
n = e.note(87, 1); n.kind, n.flick, n.air, n.cell, n.width = 'CHR', '', 'AUL', 0, 4
e.air(87, 14, 'AUR')
# 90.5: full-width traces 1/32 apart -> one scrub, left and right
e.clear(90.5, 91, ('CHR', 'FLK'))
for i in range(8): e.add('FLK', 90.5+i/16, 0 if i%2 == 0 else 5, 11)
# 91.5: three swipes over the whole width, each with traces 0.013 s apart that narrow the way it goes:
# dense, so a SLIDE from the full-width hit narrowing to that side, no lift
for m, right in ((91.5, False), (91.6875, True), (91.875, False)):
    e.c.notes = [n for n in e.c.notes if not (n.tick == e.t(m) and n.width == 16)]
    e.slide((m, 0, 16), *((m + (i+1)*4/384, 16 - w if right else 0, w, w == 3) for i, w in enumerate((13, 11, 8, 5, 3))))
# 107: both arms follow the drawing. Six rows of critical traces pulse
# under them in 5 ticks. Land on two yellow keys once, without rubbing
# before the lines end or striking again two ticks later.
e.clear(107.74, 107.76)
e.split(107, 1)
for key, cell in ((1, 5), (14, 8)):
    e.add('CHR', 107.75, cell, 3)
    e.line(107, key, 107.75, cell)
# 108-114: five guides open from the middle and stand between the six columns that are
# played: a line each, and three for the broad one in the middle.
for x, x2 in ((7.33, 2), (7.33, 4.5), (7.1, 7.1), (8, 8), (8.9, 8.9), (8.67, 11.5), (8.67, 14)):
    e.draw((108, x), (109.5, x2), (114, x2))
# 110, 112: the holds at the edges let go before the stairs between them
for a, k in ((109.75, 14), (110, 0), (112, 0), (112, 14)):
    l = e.long(a, k); l.points[-1] = (e.t(int(a+.5)+72/384), *l.points[-1][1:])
# 114: full-width hits with a pair on one side between: the other hand stays up
for m, side, b in [(114, 1, 114.375), (114.375, 14, 114.75), (114.75, 1, 115.125), (115.125, 1, 115.5), (115.5, 14, 115.75)]:
    e.split(m, 1)
for m, side, b in [(114, 1, 114.375), (114.375, 14, 114.75), (114.75, 1, 115.125), (115.125, 1, 115.5), (115.5, 14, 115.75)]:
    e.air(m, 14 if side == 1 else 1, ''); e.line(m, side, b, side)
e.split(123, 1); e.air(123, 1, 'AUL')
# the end: up with the two guides, and down
n = e.note(126.875, 1, ('FLK',)); n.kind, n.flick = 'CHR', ''; n.width = 5
e.c.notes = [x for x in e.c.notes if x is n or not (x.tick == n.tick and x.cell<6)]
e.line(126.875, 1, 128); e.line(126.875, 14, 128)

# 86: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(86, 0, 86.25, 1)

# 119.75-120.125: the two singles between chords both stay on the
# right. The left can lift on all three outer accents, 227 ms apart.
for m in (119.75, 119.9375):
    e.air(m, 0, 'AUL')
# 41.75: the narrow right sweep finishes on a directional trace. Lift
# it outwards as the left strips release together.
e.air(41.75, 14, 'AUR')
save(e, 449, 37)
