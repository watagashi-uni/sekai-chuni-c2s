"""folern APPEND"""
from song import *
e = start(2)
# 67-74 (PJSK 65-72): the flick hand stays up through pairs of taps.
# PJSK adds a third tap in 69 and 73, only 75 ms apart. Both hands
# alternate there, so keep the original lift without a line over the run.
for m, first, second in ((67, 13, 1), (68, 1, 13), (71, 1, 13), (72, 13, 1)):
    e.line(m, first, m + .375, first)
    e.line(m + .375, second, m + .75, second)
e.line(75.6875, 13, 76)                      # over the hold that follows
e.line(76.6875, 1, 77, 1)
e.line(85, 1, 85.375, 1); e.line(85.375, 13, 85.75, 13)
e.line(93, 13, 93.375, 13); e.line(93.375, 1, 93.75, 1)
# 43: both hands flick and come down together, as the official chart has it: two lines, not one and a trail
e.add('FLK', 43.25, 0, 8); e.kind(43, 1, 'CHR'); e.line(43, 1, 43.25, 1)
# 65.5: the last of the hand-offs before the drop ends in the air
e.kind(65.5, 5, 'CHR'); e.line(65.5, 5, 66)
# 89, 105: no lines. The stairs under them are TAPs (the official chart has FLKs there): they need both hands
# 81, 97, 106 (PJSK 79, 95, 104): each swipe is already played as eight
# stairs. Remove the slide inferred from the very same traces, or the hand
# must hold down the keys it strikes. Keep the opposite taps at 97.5 and 106.5.
for a, x, y in [(81.5, 0, 14), (81.75, 0, 14), (97.5, 0, 14), (97.75, 0, 14), (106.5, 14, 0), (106.75, 14, 0)]:
    sweep, = [l for l in e.c.longs if e.t(a) <= l.tick < l.last < e.t(a + .25) and l.kind == 'SLD']
    e.c.longs.remove(sweep)
    e.clear(a, a+.249); e.stairs('TAP', a, a+.25, 8, x, y, 2); e.kind(a, x, 'CHR')
e.add('TAP', 97.5, 12, 4)
e.add('TAP', 106.5, 0, 4)
# the song ends on a hand in the air beside the hold
e.line(114.90625, 14, 117)
# 10.25, 10.625 and 50.25-50.44 (PJSK 8 and 48): the wide traces
# and rolls already fit beside the held notes at their mapped widths.
# Keep those edges so the right and left rolls are mirror images.
# 66: PJSK's bar before the drop is empty; the beats are there to strike, as in the official chart
for m, cell in ((66.25, 3), (66.5, 6), (66.75, 2), (66.75, 8)): e.add('TAP', m, cell, 3)
save(e, 447, 35)
