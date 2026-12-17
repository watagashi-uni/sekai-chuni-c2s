"""箱庭のコラル APPEND"""
from song import *
e = start()
# 21.5625, 32-35, 50: PJSK strikes keys over the held strip. Keep its full width and
# use the other fingers for the taps, including the pairs straddling the centre at 50.
# 25-28: each returning arc leads into a trace on a headless short hold. Its yellow
# head and lift stay separate from the next arc, which the opposite hand takes.
# 33.875: the critical tap spans the exact keys of a headless slide. Use it as the
# yellow head so the left hand strikes once while the right lifts off the previous slide.
e.cut(33.875, 5)
e.long(33.875, 5).ex = True
# 37.875-38: both slides coincide on 4-12. Each palm covers half the middle and
# its own edge, so keep the outside taps despite the three-hand warning.
# 59-64: each trace is a separate outward swipe beside the preceding tap or slide,
# four ticks later. Keep the FLKs off the tails as drawn.
# 69.25: the second arc has already swept into the third head (8-12) after 1/32.
# Give that head an ExTAP so the sweep can continue across it. Keep all three arcs.
e.long(69.25, 9).ex = True
save(e, 324, 29)
