"""ドーナツホール 2024 APPEND"""
from song import *
e = start()
# 40.5-41: four slides, the outer two shaking out to the middle and back, the inner two swapping:
# an effect, kept as PJSK draws it (one hand a side holds two of them).
# 75-77, 125-127, 133-135: a long note held in the middle while keys are struck on both sides of it; the
# keys reach onto it (check.py lists them). PJSK's own design: the hand striking a side key covers
# the middle one with the same palm, so there are two hands, not three. Kept as they are.
# 98.75-99.75, 137-140.75: a tap or a key that swells into an eye of two slides without heads and
# ends (an effect): kept, the two slides start on the tap and close on the same keys.

# 2 and 4: alternate the flicks over the rests, starting on the left.
for m, x, y in ((2, 3, 0), (4, 8, 12)):
    e.line(m, x, m+0.25, y)
# 74 and 128: hold both slide releases up to the next chord.
for m, x, y in ((74.25, 0, 0), (74.25, 11, 12), (128.25, 0, 4), (128.25, 11, 8)):
    e.line(m, x, m+0.25, y)

# 58: answer the broad rightward flick on the left edge. Keep the
# intervening pair down before the three-key lift.
e.air(58, 0, 'AUL')
save(e, 220, 33)
