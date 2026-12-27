"""オーバーコード MASTER"""
from song import *

e = start()
# m1-4, 38-42: regular taps lead three traces along a short
# guide. Keep the hand down and show a step on the first trace.
e.c.lines.clear()
for m, x, d in ((1.125, 9, 1), (2.125, 4, -1), (3.125, 9, 1), (4.125, 4, -1),
                (38, 1, 1), (38.5, 12, -1), (40, 12, -1), (40.5, 1, 1),
                (42, 1, 1), (42.5, 12, -1)):
    e.cut(m, x)
    e.cut(m + 1/8, x + 4*d)
    e.glide(3, (m, x), (m + 1/24, x+d), (m + 1/8, x + 4*d))

# m36 and 51: the head and release are separated by a field
# of one-tick flashes. Hold the same keys throughout. Draw
# the stripes on the hold without another attack at the end.
for m, x, end in ((36, 11, 36.375), (51, 0, 52)):
    hold = e.long(m, x)
    release = e.long(end, x, end=True)
    hold.points[-1] = release.points[-1]
    e.c.longs.remove(release)
    for l in e.source.longs:
        if hold.tick < l.tick < hold.last and not l.head and not l.end:
            e.draw((l.tick/384, x+.5), (l.tick/384, x+4.5), color='BLK')

# m44: the answering stroke crosses twice the distance in
# the same time. Swipe from the tap through all three traces.
e.cut(44, 0)
e.cut(44.125, 8)
e.add('TAP', 44, 0, 3)
for i, (x, w) in enumerate(((3, 2), (5, 3), (8, 3)), 1):
    e.add('FLK', 44 + i/24, x, w, flick='R')

# m45-49: press the wide strip at the side. All eight gold
# centre taps remain separate. m64.5: the tap is the head of
# the short hold. Its terminal trace needs no second strike.
e.cut(64.5, 8)
# The seven unjudged marks inside the hold form a pierced heart.
heart = [(0, 0), (1, 2), (2.1, 6), (2.8, 10), (3.2, 15),
         (3.3, 19), (3.12, 24), (2.7, 27), (2.1, 29), (1.65, 30),
         (1.1, 29), (.58, 27), (0, 24)]
for side in (-1, 1):
    e.draw(*((64 + (201+t)/384, 8.67 + side*x) for x, t in heart), color='BLK')
write(e, 64 + 207/384, 1/384, [[(4.5, 0), (6, 3)],
                              [(11.8, 15), (15, 22), (13.35, 22)],
                              [(15, 22), (14.35, 15)]])

# m67: follow the two held tips inwards for three more traces.
# No separate strike, and no rubbing against the old release.
e.c.crushes = [z for z in e.c.crushes if z.tick//384 != 67]
for m, x, d in ((67.25, 0, 1), (67.75, 11, -1)):
    e.clear(m, m + .13, ('FLK',))
    l = e.long(m, x, end=True)
    l.points.extend([(e.t(m + 1/24), x + d*4/3, 5, False),
                     (e.t(m + 2/24), x + d*8/3, 5, False),
                     (e.t(m + 3/24), x + d*4, 5, True)])

# m75: the gold centre moves out over five slow traces.
# m76: the same brush at twice the speed goes straight into
# the final gold slide head. Play both quick swipes on the floor.
for m, d in ((75.25, 1), (75.75, -1)):
    e.cut(m, 7)
    e.cut(m + 5/24, 14 if d == 1 else 1)
    e.glide(2, (m, 7), (m + 2/24, 7+3*d), (m + 5/24, 7+7*d), ex=True)
e.swipe(76.75, 8, 'L', head='CHR')
e.swipe(76.875, 8, 'R', head='TAP')
# Rounding pinched the third flick on each side. Let the
# leading edge reach the next key so a broad swipe still
# travels through five equally wide notes without stopping.
e.place(76.8125, 4, 2, 3)
e.place(76.9375, 11, 11, 3)
e.long(77, 14).ex = True

# 24: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(24.75, 12, 24+23/24, 12)
# 53, 63 and 72: carry the left releases across the gaps to the next
# taps.
for m in (53.25, 63.25, 72.5):
    e.line(m, 0, m+0.125, 0)
# 67: alternate the flicks, starting on the right. Leave the long notes
# to the opposite hand.
for m, x in ((67, 11), (67.5, 0)):
    e.line(m, x, m+0.125, x)
# 72: keep the right hand up from the slide release to the next slide
# while the left takes the intervening tap.
e.line(72.75, 11, 72+23/24, 11)
# 73: sustain the central flick over the rest and land on the tap.
e.line(73.125, 5, 73.25, 7)
save(e, 446, 30)
