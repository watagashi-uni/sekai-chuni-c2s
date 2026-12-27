"""おぎゃりないざー EXPERT"""
from song import *
e = start()
# 5 and 37: the widened tip and the left return both have
# a genuine up flick. Lift the held hand at the release.
e.long(5, 6, end=True).air = 'AIR'
e.long(37, 1, end=True).air = 'AIR'

# 32, 37-38, 62-65 and 95: all fourteen guides start on taps.
# The hand stays on the floor through every trace. Separate the
# two hands by a key on the inward approaches. Only the original
# flicked ends lift, including the right turns at 63.5 and 65.5.
e.c.lines.clear()
for m, x, y, tip, width in ((32.25, 12, 9, 7, 4), (32.75, 0, 3, 5, 4),
                            (37.5, 0, 3, 5, 5), (37.75, 11, 8, 6, 5),
                            (38.5, 13, 11, 8, 3), (38.75, 0, 3, 5, 3)):
    # The draft used a single centre anchor for both hands at 37.75.
    if m != 37.75: e.cut(m, x)
    e.cut(m + .25, tip)
    e.glide(width, (m, x), (m + 1/8, y), (m + 1/4, tip),
            air='AIR' if m in (32.75, 37.75) else '')

# The next strike lands on the same keys just a 16th after release.
e.kind(32.5625, 8, 'CHR')

# 45: move in a single stroke across the three neighbouring
# traces. Leave the small tap just past the tip in place.
e.cut(45, 2)
e.clear(45, 45.1875, ('FLK',))
e.glide(6, (45, 1), (45 + 1/12, 4), (45.125, 5))
# 51: the left hand plays the intervening taps, freeing the
# right to lift off each of the four rightward accents.
for m in (51, 51.25, 51.5): e.air(m, 10, 'AUR')

# 61.5: keep the left lift until its zigzag starts, opposite the
# right curve. Retain the six changes of position per half-bar.
for base in (62.5, 64.5):
    for i, keys in enumerate(((0, 3, 1, 4, 3, 5, 4), (9, 7, 9, 8, 11, 9, 12))):
        m = base + i/2
        e.cut(m, keys[0])
        e.cut(m + .5, keys[-1])
        e.glide(4, *((m + j/12, x) for j, x in enumerate(keys)),
                ex=m == 62.5, air='AIR' if i else '')
e.line(61.5, 1, 62.5, 1)

# 95: alternate the two short leftward strokes. The landing beside
# the next pickup must look separate even at the same instant.
for m, x in ((95, 12), (95.25, 4), (95.5, 12), (95.75, 4)):
    e.cut(m, x)
    e.cut(m + .25, x - 4)
    e.glide(4, (m, x), (m + 1/12, x - 1), (m + .25, 9 if x == 12 else 0))

# 123-127: the original gold taps trade places. At 125.5-126.75
# each new attack starts its own guide instead of dragging one
# hand across the next four pickups. Keep the final sharp returns.
for m, k in ((123.5, 13), (124, 1), (124.75, 6), (125, 8), (125.25, 6),
             (126.75, 1), (127, 13), (127.25, 1)): e.long(m, k).ex = True
e.drop(125.5, 13)
e.clear(125.5, 126.75)
for m, x, mid, tip in ((125.5, 12, 9, 7), (125.75, 0, 3, 5),
                       (126, 12, 9, 7), (126.25, 0, 3, 5), (126.5, 12, 7, 12)):
    e.glide(4, (m, x), (m + 1/8, mid), (m + .25, tip), ex=True)
# 128-130: both hands have a full beat or more between their
# own accents, including the last overlapping pairs.
for m in (128.625, 129.375, 130.125): e.air(m, 1, 'AUL')
for m in (129, 129.75, 130): e.air(m, 13, 'AUR')

# 11, 74 and 122: hold both lifts up to the next chord.
for m, x, y in ((11, 0, 3), (11, 8, 9), (74, 0, 1), (74, 12, 11), (122.25, 0, 0), (122.25, 12, 12)):
    e.line(m, x, m+0.25, y)
# 13, 79, 112 and 116: sustain the flicks over the offbeats on the
# other side. Land on the next hit for that hand.
for m, x, y in ((13.25, 8, 8), (79.5, 8, 8), (112.75, 12, 8), (116.75, 0, 4)):
    e.line(m, x, m+0.375, y)
# 17-23: alternate the flicks, starting on the left. Leave the offbeats
# to the opposite hand.
for m, x, y in ((17, 0, 4), (19, 12, 8), (21, 0, 4), (23, 12, 8)):
    e.line(m, x, m+0.25, y)
# 112, 114 and 116: bring each raised hand back on its next tap after
# the gap.
for m, x in ((112.5, 4), (114.5, 8), (116.5, 8)):
    e.line(m, x, m+0.25, x)
# 118: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(118.5, 4, 118.75, 4)
save(e, 486, 31)
