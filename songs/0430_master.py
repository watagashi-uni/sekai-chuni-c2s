"""『んっあっあっ。』 MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# 10-12: the left hand holds the middle, is led out to the left and
# comes back; the right hand takes over in the middle at 11.25 and goes
# out to the right. Both are a guide with a trace on every step. The flick
# at 12 and the one at 16, at the end of the same figure, lift the hand.
e.follow(10, 8)
e.air(12, 8); e.air(16, 2)

# 19: the last trace of the sweep is flicked to the left. It is where
# the strip ends, so the end carries the lift and there is no key on it.
e.cut(19, 1); e.air(19, 1, 'AUL')

# 38-40.75: every key over the whole field sends out two guides, each
# to its own trace an eighth later. One hand to a half, each slides to its
# own. From 41 on both guides meet on one trace: one strip as in 34-37.
for i, (x, y) in enumerate(((1, 8), (5, 12), (0, 7), (7, 13), (1, 8), (5, 12), (0, 8), (5, 13), (5, 13), (0, 8), (3, 13), (0, 11))):
    m = 38 + i / 4
    e.clear(m + 1/8, m + 1/8, kinds=('FLK',))
    e.drop(m, 8)
    e.slide((m, 0, 8), (m + 1/8, x, 3))
    e.slide((m, 8, 8), (m + 1/8, y, 3))

# 55-59: a trace on every 48th, one wide one and a pair in turn, 286 of
# them. The hands do not move for a quarter at a time: each holds its own
# edge of the shape, which closes in, opens to the walls and closes again.
e.clear(55, 59, kinds=('FLK', 'CHR'))
e.cut(59, 5); e.cut(59, 9)
shape = ((55, 7, 0), (55.25, 5, 1), (55.5, 5, 3), (55.75, 4, 4), (56, 4, 4), (56.25, 5, 1), (56.5, 5, 0), (56.75, 4, 0),
         (57, 3, 0), (57.25, 2, 0), (57.5, 2, 0), (57.75, 3, 0), (58, 4, 0), (58.25, 5, 1), (58.5, 5, 3), (58.75, 4, 4), (59, 4, 4))
e.slide(*((m, x, w) for m, w, x in shape), ex=True, air='AIR')
e.slide(*((m, 16 - x - w, w) for m, w, x in shape), ex=True, air='AIR')

# 10 and 14: one hand is flicked off its key and has nothing until it
# joins the other one a bar later. 33.75 and 53.75: both are, before the
# next part.
e.line(10, 14, 11.25, 8)
e.line(14, 1, 15, 8)
e.line(33.75, 3, 34.75, 5); e.line(33.75, 13, 34, 8)
# 53.75: carry the two different widths through the full bar. Land
# together on the single wide hit before the speed jump.
e.land_pair(53.75, 2, 10, 54.75, 8)

# 20 and 24: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((20, 12, 9), (24, 0, 3)):
    e.line(m, x, m+0.125, y)
# 23 and 27: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x in ((23, 4), (23.25, 8), (27, 8), (27.25, 4)):
    e.line(m, x, m+0.1875, x)
# 59: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(59, 4, 59.1875, 0)
e.line(59, 8, 59.1875)
save(e, 430, 28)
