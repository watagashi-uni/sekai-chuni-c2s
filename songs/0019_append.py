"""シャルル APPEND"""
from song import *
e = start()
# 1-7: one trace a lane group each bar under a guide that widens to the whole field and narrows to the
# right: lone FLKs, each its own swipe (draft); the guide starts on the first trace and only leads the
# hand, so it is not drawn.
# 30.25: a slide cut in two with an unjudged join: one SLIDE through it (draft).
# 58.375-58.75: four holds struck in pairs under full-width traces every 1/32: the traces are nodes of
# the held notes (draft), each hold lifts with its own side flick.
# 60: the guides fanning out from the last four taps only lead the hands off the field: not drawn (draft).

# 9, 10 and 11: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((9.75, 12), (10.75, 0), (11.75, 12)):
    e.line(m, x, m+0.25, x)
# 22: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(22.25, 4, 22.4375, 0)
# 26: keep the right hand up from the slide release to the next hold
# while the left follows the long note.
e.line(26.75, 12, 27, 8)
save(e, 19, 29)
