"""一億年恋してる MASTER"""
from song import *
e = start()

# m2-4: the two traces between a gold strike and the first
# curve take just 28 ms. Start sliding on the actual strike;
# the hand on the other side still lifts at each exchange.
for m, x, k in [(2, 11, 7), (2.5, 0, 4), (3, 11, 7), (3.5, 0, 4)]:
    e.cut(m, x)
    l = e.long(m+9/384, k)
    l.ex = True
    l.points.insert(0, (e.t(m), x, 5, True))

# m10/28/29/37: none of these guides starts with a lift. Mark
# the middle of the arc, draw the three diagonals with straight
# edges, and turn sharply at each of the four returns.
e.c.lines = [l for l in e.c.lines if l.points[0][0] >= e.t(38)]
e.cut(10, 12)
e.cut(10.375, 7)
e.cut(10.75, 12)
e.slide(*[(10+i/32, 7+5*((i-12)/12)**2, 4, i % 12 == 0) for i in range(25)], ex=True)

for m, x, y in [(28.5, 6, 12), (28.75, 1, 7), (29.75, 12, 6)]:
    e.cut(m, x+1)
    e.cut(m+.25, y+1)
    e.slide((m, x, 3), (m+.125, (x+y)//2, 3), (m+.25, y, 3))
for m, x, y in [(37, 13, 8), (37.25, 5, 0), (37.5, 8, 13), (37.75, 0, 5)]:
    e.cut(m, x)
    e.cut(m+.25, x)
    e.slide((m, x, 3), (m+.125, y, 3), (m+.25, x, 3))

# m37.5: the left trace continues onto the right-hand return.
# Keep the right tap on its outer two keys beside the step.
e.add('CHR', 37.5, 9, 2)

# m26/27: two quick flicks slide directly onto each new strip.
e.long(26.5, 8).ex = True
e.long(27, 0).ex = True

# m35/67: the same nine positions sweep across to an UP.
# The reprise starts at the tip of a real curve. Keep its
# approach and turn, then run the same five-key edge to the lift.
for m in (35.75, 67.75):
    e.drop(m if m < 40 else m+1/32, 11)
    e.glide(5, (m, 11), (m+3/32, 7), (m+5/32, 4), (m+.25, 0),
            air='AIR', ex=True)

# m40: the tap starts the headless curve beside the hold
# that just ended. Keep its three free keys clear on the beat.
e.cut(40.5, 5)
turn = e.long(40.5, 5)
turn.ex = True
turn.points[:1] = [(turn.tick, 5, 3, True), (turn.tick+2, *turn.at(turn.tick+2), False)]

# m58: the left accent already touches the first full-width
# trace. Widen from it, showing every trace under the alternate
# hits. The full UP at 59 is a separate strike.
e.drop(58.53125, 1)
e.cut(58.5, 0)
e.slide((58.5, 0, 8), *[(58.5+i/32, 0, 16) for i in range(1, 16, 2)], ex=True)

# m67: the tiny repeats on each side are critical strikes.
for i, x in enumerate((11, 8, 5, 3, 0)):
    e.long(67+i/8, x).ex = True

# m71: the four narrowing traces all cover the held left edge.
# Keep the right strike at m72 clear of the taper.
e.cut(71.75, 0)
e.clear(71.8, 72.01, ('FLK',))
e.slide((71.75, 0, 13), (71.8125, 0, 10.4, False), (71.875, 0, 8),
        (71.9375, 0, 5.9, False), (72, 0, 4), ex=True)

# m87: both taps cover their slow traces as the hands part.
# Keep the rhythm on the strips without four extra flicks.
e.clear(87.375, 87.51)
for x, k, y in ((4, 3, 1), (8, 9, 11)):
    e.glide(4, (87.375, x), (87.4375, k), (87.5, y))


# m25: the gold tap on the left covers four stationary
# traces. The narrowing slide that follows also starts on a
# trace. Keep the hand down all the way to the actual lift.
e.cut(25.75, 2)
e.drop(25.875, 2)
arm = e.long(26, 2)
arm.points[:0] = [(e.t(25.75), 0, 7, True), (e.t(25.875), 0, 8, True)]
arm.ex = True

# 20-22 and 40: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((20.75, 8, 9), (21.75, 4, 3), (22.75, 11, 9), (40.25, 0, 5)):
    e.line(m, x, m+0.25, y)
# 34: carry the right flick outwards to the next slide.
e.line(34.75, 8, 35, 8)
# 40: bring both hands in from the outer lifts to the narrower chord.
e.line(40.875, 0, 41.125, 3)
e.line(40.875, 12, 41.125, 9)
# 48 and 49: alternate the flicks, starting on the right. Leave the
# ground notes to the opposite hand.
for m, x in ((48.5, 11), (49.5, 0)):
    e.line(m, x, m+0.5, x)
# 51: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(51.5, 11, 51.75, 9)
# 74: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(74.75, 0, 75.125, 0)
# 82: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(82.75, 0, 83.125, 0)

# 62.875: let the right take the three free keys beside the
# left tip. Left returns to its tap while the arc swings out.
e.handoff(62.875, 9, 3)

# 42: sweep left over the two traces off each strike. At 61.25 the
# right starts first. At 61.5 the left joins it for a trip to the
# right and back. Preserve both holds between jumps and both lifts at
# 62.
for m, x in ((42, 12), (42.25, 4), (42.5, 12)):
    e.lead_in(m, x, 9, x-4)
e.lead_in(61.25, 11, 9, 7)
e.lead_in(61.5, 0, 9, 4, side='L')
e.lead_in(61.5, 7, 9, 11, side='R', tail=True)
e.lead_in(61.75, 4, 9, 0, side='L', tail=True)
e.lead_in(61.75, 11, 9, 7, side='R', tail=True)
save(e, 795, 31)
