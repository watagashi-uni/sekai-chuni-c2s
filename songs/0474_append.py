"""キラー APPEND"""
from song import *
e = start()
# 0.125-0.5, 0.625-0.875: a one-lane TAP with a guide that stays on its keys, and three traces
# 1/32 apart at the guide's end. The guide tells the finger to stay down from the TAP on, the traces
# pass under it: one HOLD from the TAP to the last trace (the draft: the TAP, then a short ExTAP hold
# on the traces, struck again).
for m, m2, key in ((.125, .4375, 6), (.625, .8125, 10)):
    e.cut(m, key); e.drop(m2, key)
    e.hold(m, m2 + 1/16, key, 2)
# 23.5, 44: keys struck on a slide (PJSK's own); check.py lists them.
# 69.75-70: a stair of critical traces 0.038 s apart from the left, crossing the other hand's slide
# going left: each its own ExTAP (draft stairs()), the last a flick right as PJSK has it.

# 26: keep the right hand up from the hold release to the next tap
# while the left follows the long note.
e.line(26.5, 12, 26.75, 12)
# 65: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(65.875, 12, 66.125, 12)

# 71.96875: take all three traces to the left edge as the two strips
# release on the right.
e.flicks(72 - 1/32, 1/64, 'LLL')
save(e, 474, 33)
