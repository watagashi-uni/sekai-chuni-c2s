"""群青讃歌 APPEND"""
from song import *
e = start()
# 0, 64: headless long notes that leave a struck key together (four at 0, six at 64): SLIDE heads on
# the key, as official charts stack a TAP and slide heads; the shapes (the weave at 0-3.5, the fan that
# closes on both edges at 64-66) as PJSK draws them.
# 22.875-24: a guide shaking left and right every 1/64 and opening up after the holds end: an effect,
# drawn once as a trail (draft).
# 31.375-39.75: four wide slides struck as a stair, spread to the whole field and narrowed again; the
# full-width traces at 36 and 37 are on them (nodes). Both hands lie on the field; at 39.25-39.75 the
# three ends flick up one by one, a hand lifting each time while the other keeps the rest.
# 41.969-42: the right hand's slide ends on 4-9 and swipes right over two critical traces (FLK), 0.045 s
# before the left hand strikes the two slide heads on 0-4 and 4-8: the swiping hand is on their keys
# just before. ExTAP heads.
for key in (0, 4): e.long(42, key).ex = True
# 42.375, 46.375, 50.375: slides that swing across to the other side while a new one comes the other
# way (PJSK's swap): the hands stay on their halves and cover both paths.
# 62.125-62.375, 63.125-63.375: three slides crossing, each end flicked up 1/8 apart. The hand that
# keeps the last slide also has the middle one's end (they run together on the same keys), so it
# cannot lift there without letting go of the last: the middle end is a plain end (draft thin_airs()).

# 55 and 56: sustain the flicks over the offbeats on the other side.
# Land on the next hit for that hand.
for m, x in ((55.25, 4), (55.5, 8), (56.75, 8)):
    e.line(m, x, m+0.25, x)
# 62: carry the right slide release straight up to the next slide.
e.line(62.375, 13, 62.625, 12)
save(e, 141, 29)
