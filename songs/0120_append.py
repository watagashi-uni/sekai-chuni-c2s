"""いかないで APPEND"""
from song import *
e = start()
# A hold that ends on a flick up, a guide that stays over it and the same flick every 1/8
# on it, while the other hand follows a slide: one AIR line, and a plate on it for each flick.
for m, key, m2 in ((18.25, 2, 18.75), (19.25, 5, 19.75), (20.25, 8, 21.75), (22.25, 13, 22.75), (23.25, 10, 23.75), (24.25, 8, 25.75), (68.25, 11, 69.5)):
    e.bounce(m, key, m2)
# 20-21 and 24-25: the slide curves a third of a key inside four
# plates. Give up one key on the inner edge and keep every pulse.
for z in e.c.crushes:
    if z.interval and z.tick in (e.t(20.625), e.t(21.375), e.t(24.625), e.t(25.375)):
        z.cell = z.cell2 = 5 if z.tick < e.t(22) else 6
        z.width = z.width2 = 5

# 16 and 30: carry the right flicks across the gaps to the next hits.
for m, x, y in ((16.25, 8, 8), (30, 11, 8)):
    e.line(m, x, m+0.25, y)
# 41: keep the left hand up from the slide release to the next slide
# while the right takes the intervening tap.
e.line(41.625, 0, 42, 0)
# 42 and 43: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((42, 8), (43, 1)):
    e.line(m, x, m+0.25, x)
# 61: keep the right hand up from the hold release to the next tap
# while the left follows the long note.
e.line(61.5, 12, 61.75, 9)
save(e, 120, 27)
