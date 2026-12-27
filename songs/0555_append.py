"""フュージョン APPEND"""
from song import *
e = start()
# 10: the right hand flicks up every 80 ms in place. Mark the beats
# on a single lift and land it on the trace head at 10.75. Plates
# would hide that head. Keep all four intervening hits on the left.
rise = e.up_run(10, 10.6875, 12, actions=(10.25, 10.5))
rise.points[-1] = (*e.long(10.75, 9).points[0][:3], 5, True)
# 59.39, 61.39: a plain trace 1/64 after a slide ends, half on the keys it ends on (shifted towards the
# next slide): PJSK's finger still on that end takes it. As a FLK it is a flick off the tail while the
# other hand holds its slide: it is that end.
e.cut(59.390625, 5)
e.cut(61.390625, 8)
# 25, 55, 57, 67-70: check.py's notes on long notes are PJSK's own: holds and slides with keys struck
# across them (55, 57: two holds in one half with the middle key between them, one hand).
# 86.75: a critical tap swept left through two critical traces 1/64 apart into a slide's head: the FLKs
# follow the leftward motion. Keep the other hand's outside lift
# and let the moving hand reach the gold head without stopping.
for t in (86.765625, 86.78125):
    e.note(t, 9).flick = 'L'
e.long(86.796875, 7).ex = True

# 0: bring both hands in from the outer flicks to the narrower chord.
e.line(0.25, 0, 0.5, 3)
e.line(0.25, 12, 0.5, 9)
# 62: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(62.25, 3, 62.5, 0)
save(e, 555, 34)
