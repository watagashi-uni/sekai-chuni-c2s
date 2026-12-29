"""成敗いたAAAAAす！ MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# m2-3 and m72-79: the changing widths are strokes of letters.
# Redraw the crossbars with the stems so the writing reads on the
# holds, leaving the rising lines of the introduction in place.
e.c.crushes = [q for q in e.c.crushes if q.tick // 384 not in (2, 3, 56, 57, 89, 90)
               and not 72 <= q.tick // 384 < 80]
glyphs = {
    'W': [[(0, 1), (.23, 0), (.5, .88), (.77, 0), (1, 1)]],
    'E': [[(1, 1), (0, 1), (0, 0), (1, 0)], [(0, .5), (.86, .5)]],
    'A': [[(0, 0), (.5, 1), (1, 0)], [(.19, .39), (.81, .39)]],
    'R': [[(0, 0), (0, 1), (.8, 1), (1, .8), (.8, .53), (0, .53), (1, 0)]],
    'J': [[(0, .3), (.14, .08), (.5, 0), (.87, .1), (1, .32), (1, 1)]],
    'P': [[(0, 0), (0, 1), (.76, 1), (1, .8), (.8, .44), (0, .44)]],
    'N': [[(0, 0), (0, 1), (1, 0), (1, 1)]],
    'S': [[(1, .84), (.75, 1), (.2, 1), (0, .78), (.17, .55),
           (.83, .45), (1, .22), (.8, 0), (.25, 0), (0, .16)]],
    'H': [[(0, 0), (0, 1)], [(0, .5), (1, .5)], [(1, 0), (1, 1)]],
    'O': [arc(.5, .5, .5, .5, 0, 2, 12)],
    'Y': [[(0, 1), (.5, .55), (1, 1)], [(.5, .55), (.5, 0)]],
}

for word, t, times, size, xs, width in (
        ('WE', 2, (102, 102), 18, (1.9, 9.7), 3.25),
        ('ARE', 2, (198,)*3, 18, (.7, 5.9, 11.1), 3.3),
        ('JAPANESE', 2, range(288, 480, 24), 18, (.6, 2, 4.1, 5.6, 7.7, 9.3, 11.1, 12.9), 2.5),
        ('HERO', 3, (108, 153, 201, 246), 30, (.8, 4.6, 7.1, 10.6), 4.3)):
    for ch, off, x in zip(word, times, xs):
        write(e, t + off/384, size/384, glyphs[ch], x=x, wide=5.7 if ch == 'W' else width)

# m72-79: the two rows of capitals and the small kana underneath
# move to the other side with the short hold in every other pair.
kana = [
    [(.05, .76), (.94, .83)], [(.46, 1), (.14, .44), (.73, .5),
                                (.96, .36), (.89, .15), (.39, 0)],
    [(.34, .79), (.78, .68)], [(.08, .48), (.91, .53), (.1, 0)],
    [(.48, .23), (.68, .03), (1, .04)],
    [(.07, .73), (.94, .81)], [(.04, .48), (.97, .57)],
    [(.4, 1), (.79, .3), (.56, .34)], [(.18, .28), (.1, .12), (.43, 0), (.87, .02)]]
for m in (72, 74, 76, 78):
    side = 0 if m in (72, 76) else 4
    for ch, x in zip('HEY', (.65, 4.7, 8.45)):
        write(e, m + 7/24, 1/12, glyphs[ch], x=side+x, wide=2.85)
    for ch, x in zip('YO', (2, 7.2)):
        write(e, m + 19/24, 1/12, glyphs[ch], x=4-side+x, wide=3.4)
    for i, pieces in enumerate((kana[:2], kana[2:5], kana[5:])):
        write(e, m + 1 + 7/24, 1/12, pieces, x=side+.6+3.9*i, wide=3)

# At m2-3 and m72-79 the wide blocks of the crossbars are several
# ticks tall. Give their flat strokes a tick on either side as well.
for q in list(e.c.crushes):
    if q.tick // 384 in (2, 3, *range(72, 80)) and q.duration == 1 and q.shape == 'AxisZ':
        for d in (-1, 1):
            e.draw(((q.tick+d)/384, q.cell+.5), ((q.tick+d)/384, q.cell2+.5), color='BLK')

# m44: the little face spans the wide slide. m56-57 and 89-90:
# each matching pair of curved strokes opens out on a short hold.
# The midpoints of the bulges were lost as disconnected dashes.
for l in source.longs:
    if l.head or l.end or l.tick // 384 not in (44, 56, 57, 89, 90):
        continue
    e.draw(*((t/384, l.at(t)[0] + l.at(t)[1]/2)
             for t in range(l.tick, l.last+1, 3)), color='BLK')

# m80: the two flashes at 16x last only a few chart ticks. Keep
# the swelling stroke, hook and cross at their original scroll times.
for l in source.longs:
    if l.tick // 384 == 80 and not l.head and not l.end:
        if l.tick == e.t(80) + 49:
            e.draw((80 + 49/384, 5.33), (80 + 49/384, 10.67), color='YEL')
        else:
            e.draw(*((t/384, x+w/2) for t, x, w, _ in l.points), color='YEL')

# m39: the four full-width flicks alternate R/L. Take the left
# hand up on the last left flick, then the right on its first up.
# Both stay up for the alternating double and full-width flicks,
# with the right pickup itself playing its first up at 39.5.
# Only the already raised left hand needs a plate on that beat.
e.long(39, 7, end=True).air = 'AUR'
e.air(39.125, 7, 'AUL')
e.air(39.25, 7, 'AUR')
e.clear(39.5, 40.01)
e.line(39.375, 5, 40, via=[(39.5, 0, 8, 5)])
e.c.lines[-1].points[-1] = (e.t(40), 0, 8, 5, True)
e.add('CHR', 39.5, 8, 8)
e.line(39.5, 12, 40)
e.plates(*[(n.tick/384, *span(n.cell, n.width), 5) for n in source.notes
           if e.t(39.5) <= n.tick <= e.t(40) and n.flick == 'U'
           and (n.tick > e.t(39.5) or n.cell < 8)])

# m44.5: the right zero-length start and end frame the same broad
# slide. Hold the right side to the missing outward flick.
e.cut(44.5, 10)
e.hold(44.5, 44.6875, 8, 8, air='AUR')

# m51 and 88: three short traces per hand pull the two gold
# taps inward in 63 ms, meeting on one wide centre trace in m88.
for m in (51.375, 51.625, 88.375, 88.625):
    a = e.t(m)
    e.clear(m, m + 19/384)

    for n in source.notes:
        if not a <= n.tick <= a+18: continue
        x, w = span(n.cell, n.width)
        if not n.trace:
            e.add('CHR', m, x, w)
        else:
            # At 88 the centre is one flick. Avoid cancelling the
            # inward travel of mirrored fingers on a single row.
            if x == 4 and w == 8: w -= 1
            e.add('FLK', n.tick/384, x, w, flick='R' if x < 8 else 'L')
# m72-75: each full up trace releases the preceding lettered
# hold or moving slide, like the actual lift tails in m76-79.
e.clear(72, 76, ('FLK',))
e.add('CHR', 72, 0, 16, air='AIR')
for i in range(1, 8):
    m = 72 + i/2
    e.long(m, 14 if m == 74 else 7, end=True).air = 'AIR'

# m92.875: left goes up with the centre while right taps outside.
# Right takes the following centre lift over the new left slide.
e.air(92.875, 6, 'AUL')

# 13: carry the left flick straight up to the next slide.
e.line(13.5, 0, 14, 0)
# 14-18 and 65-67: sustain the flicks over the offbeats on the other
# side. Land on the next hit for that hand.
for m, x, y in ((14.25, 11, 9), (18.75, 9, 9), (65, 8, 8), (67, 0, 0)):
    e.line(m, x, m+0.25, y)
# 15 and 21: keep both hands up from the flicks to the next pair of
# hits.
for m, x, y in ((15.75, 0, 0), (15.75, 12, 8), (21.75, 4, 0), (21.75, 9, 12)):
    e.line(m, x, m+0.25, y)
# 17: carry the left flick straight up to the next tap.
e.line(17.75, 3, 18, 0)
# 19 and 58: sustain the flicks over the long notes on the other side.
# Land on the next tap for that hand.
for m, x, y in ((19.75, 9, 11), (58, 12, 12), (58.5, 0, 0)):
    e.line(m, x, m+0.25, y)
# 52: alternate the flicks, starting on the right. Leave the long notes
# to the opposite hand.
for m, x in ((52, 12), (52.5, 0)):
    e.line(m, x, m+0.1875, x)
save(e, 472, 31)
