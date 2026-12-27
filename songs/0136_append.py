"""チルドレンレコード APPEND"""
from song import *
e = start()
# 63.75-64: after the two hands fan apart, the three
# single upward traces move back left from the right edge.
# Follow them inwards before the next paired stroke.
e.flicks(63.8125, 1/16, 'LLL')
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
# 76.875: the wide gold tap is the head of the headless hold.
# At 77 the other hand lifts through six expanding up traces and
# stays up for 71 ms more to finish with the held hand.
e.cut(76.875, 1)
e.long(76.875, 1).ex = True
rise = e.up_run(77.125, 77.6875, 6, actions=(77.375,))
rise.points[-1] = (e.t(77.75), *rise.points[-1][1:])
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

# 66 and 102: the two traces off each outside tap go inwards.
# The opposite hand can still lift out at 102.
e.flow(66.5, 66.78125)
e.flow(102.25, 102.53125)

# 23 and 73: hold both lifts through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((23.375, 4, None), (23.375, 9, 8), (73.875, 0, None), (73.875, 11, 9)):
    e.line(m, x, m+0.25, y)
# 24-29: sustain the hold releases over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((24.875, 8, 9), (25.875, 9, 11), (26.875, 11, 9), (28.875, 0, 0), (29.875, 0, 0)):
    e.line(m, x, m+0.25, y)
# 27: carry the right flick straight up to the next tap.
e.line(27.875, 8, 28.125, 9)
save(e, 136, 34)
