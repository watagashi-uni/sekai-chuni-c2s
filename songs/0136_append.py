"""チルドレンレコード APPEND"""
from song import *
e = start()
# 8-12, 10-15: two crossing critical slides that swell and narrow (an effect, kept as PJSK draws them).
# 10: the second starts without a head of its own on the keys the first one widens over (0-2.7 at 9
# to 0-8 at 10): the hand that holds the first is already on it, and presses the head's last keys
# early as the first widens. An ExTAP head, as the mirrored one at 14 already is.
e.long(10, 0).ex = True
# m22-23: the right gold tap starts the second strip.
# Both traces meet headless holds on exactly the same keys
# in the stop. Keep holding through the flash and lift together.
e.cut(22.125, 13)
e.long(22.125, 13).ex = True
for head, key in ((8, 4), (12, 9)):
    l = e.long(22.125, head)
    r = e.long(22.875, key)
    l.points[-1:] = r.points
    l.air = r.air
    e.c.longs.remove(r)
# 24-31: flick-up traces every 1/8 on a held note: FLKs on the HOLD, the hold kept (draft).
# 40-47: one hand holds a winding slide while the other flicks up, follows a guide in the air and
# lands on the next note: AIR lines along the guides (draft). At 41.875 and 43.875 one hand lands as
# the other lifts: two hands, each line its own hand's.
# 65.5: the two slides meet on 7-9. The first trace runs out to
# the left, so only its three new keys precede the next left flick.
e.place(65.5, 5, 4, 3)
# 78-79: holds under one hand while the other holds the winding slide; the shaking marks on them are
# drawn as black trails (draft). check.py lists the heads on the slide: PJSK has them so.
# 86-91: both hands hold the outer slides throughout and play the middle with their thumbs; check.py
# counts three long notes apart at 87.25, 90.625, 90.75: they are two hands, each with an outer slide
# and what is next to it.
# 32.25 and 36.25: the free hand sweeps past the held strip from
# the gold tap. At 108 the five traces alone run up the staircase.
e.swipe(32.25, 1, 'R', head='CHR')
e.swipe(36.25, 13, 'L', head='CHR')
e.swipe(108 + 1/32, 4, 'R')
save(e, 136, 34)
