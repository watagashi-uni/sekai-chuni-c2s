"""アンテナ39 MASTER"""
from song import *

e = start()

# m9-11: a note with a flag on the left strip, a round loop
# followed by a K on the right. The source varies the width
# of the strokes, so tracing the centres would lose the loops.
e.c.crushes = [z for z in e.c.crushes if z.tick//384 not in (9, 11, 47)]
write(e, 9.5, 1/384, [arc(2.35, 12, 1.45, 7.5, 0, 2, 16),
                       [(3.8, 12), (3.8, 47), (4.3, 43), (5.3, 39),
                        (5.9, 36), (6, 32), (5.75, 28)]])
write(e, 11.875, 1/384, [arc(11.48, 11, 1.32, 9, 0, 2, 16),
                         [(12.5, 26), (12.5, 44)], [(15, 44), (12.5, 35), (15, 26)]])

# m34-35: both hands are already down on the fan. Every one
# of the fourteen short strips starts on a trace during the
# scroll jumps. Show each change on the same two held hands.
for x in (0, 8):
    fan = e.long(35, x, end=True)
    for t in (0, 24, 48, 72, 96, 144, 168):
        flash = e.long(35 + t/384, x)
        fan.points.append(flash.points[-1])
        e.c.longs.remove(flash)

# m35: the unjudged gold strokes spell HA / TSU / NE / MI / KU
# in five separate windows at eight times normal scroll speed.
# Keep each letter within the original five ticks, before the
# next jump. Crossbars are their own strokes, never extra notes.
glyphs = {
    'H': [[(0, 0), (0, 5)], [(0, 2), (1, 2)], [(1, 0), (1, 5)]],
    'A': [[(0, 0), (.45, 5), (.55, 5), (1, 0)], [(.2, 2), (.8, 2)]],
    'T': [[(0, 5), (1, 5)], [(.5, 5), (.5, 0)]],
    'S': [[(1, 4), (.8, 5), (.25, 5), (0, 4), (.15, 3), (.85, 2),
           (1, 1), (.75, 0), (.2, 0), (0, 1)]],
    'U': [[(0, 5), (0, 1), (.2, 0), (.8, 0), (1, 1), (1, 5)]],
    'N': [[(0, 0), (0, 5), (1, 0), (1, 5)]],
    'E': [[(1, 5), (0, 5), (0, 0), (1, 0)], [(0, 2), (.8, 2)]],
    'M': [[(0, 0), (0, 5), (.5, 1), (1, 5), (1, 0)]],
    'I': [[(.5, 0), (.5, 5)], [(0, 5), (1, 5)], [(0, 0), (1, 0)]],
    'K': [[(0, 5), (0, 0)], [(1, 5), (0, 2), (1, 0)]],
}
# At 8x a single-tick diagonal is as high as a fifth of a
# letter. Draw the horizontal bars as a row of short uprights.
def bar(m, tick, a, b, height):
    count = max(1, round(abs(b-a)*4))
    for i in range(count+1):
        x = a + (b-a)*i/count
        e.draw((m + tick/384, x), (m + (tick+height)/384, x), color='BLK')


for t, word, width, starts in ((27, 'HA', 4, (2, 10)), (51, 'TSU', 3.4, (.8, 6.3, 11.8)),
                               (75, 'NE', 4, (2, 10)), (147, 'MI', 4, (2, 10)),
                               (171, 'KU', 4, (2, 10))):
    for letter, x in zip(word, starts):
        for stroke in glyphs[letter]:
            for (a, y), (b, v) in zip(stroke, stroke[1:]):
                if y == v:
                    bar(35, t + min(y, 4), x + width*a, x + width*b, 1)
                else:
                    write(e, 35 + t/384, 1/384, [[(a, y), (b, v)]], x, width)
                    e.c.crushes[-1].shape = 'DEF'

# m38: the left hand stays up while the right slide opens.
# m43 and m67: the overlapping starts are real two-hand attacks.
e.line(38.875, 0, 39.375)

# m47: the two crossing strokes meet at the top point of the
# star. Keep that point as well as the long horizontal beam.
write(e, 47, 1/384, [[(14.35, 51), (4, 12), (8, 72), (12, 12), (1.65, 51)]])
bar(47, 50, 1.65, 14.35, 3)

# 2, 4 and 6: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((2.25, 0, 4), (4.25, 11, 8), (6.25, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 2: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(2.75, 0, 3, 0)
# 10 and 12: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((10.8125, 12, 9), (12.8125, 0, 0)):
    e.line(m, x, m+0.1875, y)
# 26: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((26, 0, 0), (26.5, 11, 12)):
    e.line(m, x, m+0.25, y)
# 53-57 and 62-66: sustain the flicks over the offbeats on the other
# side. Land on the next hit for that hand.
for m, x, y in ((53.5, 0, 0), (57.5, 12, 11), (62, 0, 0), (62.75, 11, 9), (66, 12, 12), (66.75, 1, 3)):
    e.line(m, x, m+0.25, y)
# 61 and 65: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((61.5, 0), (65.5, 8)):
    e.line(m, x, m+0.25, x)
# 61-66: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((61.75, 12, 8), (62.5, 1, 5), (65.75, 0, 4), (66.5, 11, 8)):
    e.line(m, x, m+0.1875, y)
save(e, 525, 30)
