"""フュージョン APPEND"""
from song import *
e = start()
# 10-10.6875: a trace flicked up every 1/16 (0.08 s) in one place while the other hand taps on the left:
# kept as the draft's FLKs, a rub in place. Not an AIR line with plates (幾望の月 11.5): a slide starts on
# the same keys 1/16 after the last one, and plates would stand in front of it.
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
save(e, 555, 34)
