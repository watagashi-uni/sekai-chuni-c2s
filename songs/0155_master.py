"""心拍数♯0822 MASTER"""
from song import *
e = start()

# m11.375: carry the lifts across the gap to the next keys.
e.kind(11.375, 5, 'CHR')
e.line(11.375, 5, 11.625, 4)
e.line(11.375, 13, 11.625, 12)
e.line(13.375, 0, 13.625, 0)
e.kind(13.375, 8, 'CHR')
e.line(13.375, 8, 13.625, 8)
e.kind(15.375, 3, 'CHR')
e.line(15.375, 3, 15.625, 4)
e.kind(15.375, 11, 'CHR')
e.line(15.375, 11, 15.625, 12)
e.line(17.375, 0, 17.625, 4)
e.line(17.375, 7, 17.625, 12)
e.line(19.375, 0, 19.625, 0)
e.line(19.375, 13, 19.625, 8)

# 21 and 23: hold both slide releases up to the next chord.
for m, x, y in ((21.375, 0, 0), (21.375, 13, 8), (23.375, 5, 4), (23.375, 8, 12)):
    e.line(m, x, m+0.25, y)
# 26 and 30: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((26.375, 12), (30.375, 0)):
    e.line(m, x, m+0.25, x)
# 28: keep the left hand up from the slide release to the next slide
# while the right follows the long note.
e.line(28.1875, 0, 28.375, 0)
# 33: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(33.75, 4, 33.9375, 4)
# 36: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(36.1875, 12, 36.3125, 12)
save(e, 155, 27)
