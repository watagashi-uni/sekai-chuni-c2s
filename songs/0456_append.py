"""幾望の月 APPEND"""
from song import *
from draft import bend, control_span
e = start()
# 11.5: a trace flicked up every 0.054 s in one place, wider and wider: the arm goes up once and stays up
# to the last of them, through plates that open the same way. The next note is half a second later.
e.clear(11.5, 11.95, ('FLK',))
e.add('CHR', 11.5, 9, 3, 'AIR'); e.line(11.5, 9, 11.9375)
e.crush(11.53125, 11.9375, 9, 3, height=2.5, cell2=5, w2=11, height2=6.5, every=1/32)
# m41.75: the repeated up traces already play on the AIR line.
# Remove their duplicate ground sweep. The left slide releases
# here, the right keeps widening to m42.25. Keep the unrounded
# inner edges on the right so its hidden points cannot chain
# onto the other slide's release when the file is read back.
e.drop(41.75, 8)
e.clear(41.75, 42.25, ('FLK',))
right = e.long(41.25, 12)
source = next(l for l in e.source.longs if l.tick == right.tick and l.last == right.last)
first, last = right.points[0][:3], right.points[-1][:3]
a, b = [(t, *control_span(*source.at(t))) for t in (e.t(41.5), e.t(41.75))]
right.points[1:-1] = (bend(first, a, source) + [(*a, False), (*b, False)]
                      + bend(b, last, source))
e.line(41.75, 8, 42.25)
e.crush(41.78125, 42.21875, 7, 3, height=2.5, cell2=3, w2=10, height2=6.5, every=1/32)
# 43.75, 45.25: a narrow trace that creeps along its guide, a key and a bit every 0.11 s, while the other hand
# taps at the edge: the hand slides.
for m, cell in ((43.75, 4), (45.25, 0)):
    for i in range(8): e.cut(m+i/16, round(cell+(i+1)*4/3))
    e.slide((m, cell, 3), (m+7/16, cell+9, 3), ex=True)

# 16: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(16.9375, 8, 17.1875, 8)
# 19: sustain the central flick over the rest and land on the tap.
e.line(19.9375, 4, 20.125, 7)
# 27: sustain the central flick over the rest and land on the slide.
e.line(27.5, 4, 27.75, 8)
save(e, 456, 33)
