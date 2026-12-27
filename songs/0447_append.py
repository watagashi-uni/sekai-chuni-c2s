"""folern APPEND"""
from song import *
e = start(2)
# 19-25 (PJSK 17-23): wide traces extend to one side of each
# release. Flick only over the free half, towards the new keys.
for m, x, way in ((19.875, 0, 'L'), (20.875, 8, 'L'), (21.875, 12, 'R'),
                  (23.875, 12, 'R'), (24.875, 4, 'R'), (25.875, 0, 'L')):
    e.place(m, x, x, 4)
    e.note(m, x).flick = way
# 107-108: both hands spread at once. Leave both HOLD tails clear.
for m, x, w in ((107.1875, 0, 4), (108.1875, 3, 2)):
    e.place(m, x, x, w)
    e.place(m, 15 - x, 16 - x - w, w)
# 37-38 and 45-46 (PJSK 35-36 and 43-44): the free hand sweeps
# straight off a short HOLD while the other stays down. Keep all four
# flicks 50 ms apart. Only the three keys beyond the HOLD are new on
# the first beat; a SLIDE head over the release would need another hit.
for m, ways in ((37, 'LRLR'), (45, 'RLRL')):
    for i, way in enumerate(ways):
        at = m + 1/8 + 3*i/8
        key = 13 if way == 'L' else 1
        e.swipe(at, key, way)
        e.place(at, key, 9 if way == 'L' else 4, 3)

# 46.5 (PJSK 44.5): two real taps each send one hand across and back.
# Turn the flicks at the wide trace, leaving the other hand free to land.
e.swipe(46.5, 1, 'RRRLLL', head='CHR')
e.swipe(46.75, 13, 'LLLRRR', head='TAP')
# 95 and 96 (PJSK 93 and 94): the same tap and swipe as on either
# side of these bars, with four flicks instead of two.
e.swipe(95, 13, 'L', head='CHR')
e.swipe(96, 1, 'R', head='CHR')
# The moving hand still brushes the next keys on its way past.
# Keep the protection at the chord and on the two return taps.
e.long(47, 3).ex = True
for m, key in ((47, 6), (95.125, 13), (96.125, 1)): e.kind(m, key, 'CHR')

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

# 19-25: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((19.25, 0, 0), (20.25, 12, 9), (21.25, 12, 12), (22.25, 0, 3), (23.25, 12, 12),
                (24.25, 0, 3), (25.25, 0, 0)):
    e.line(m, x, m+0.25, y)

# 38, 67-72, 75-76, 85, 93 and 101: the free hand brushes across all
# three traces from the opposite key. Keep the other hand on its lift
# or the two narrow holds.
for m, way in ((67, 'RL'), (68, 'LR'), (71, 'LR'), (72, 'RL')):
    for i, side in enumerate(way):
        e.flicks(m + 3*i/8 + 1/32, 1/32, side * 3)
for m, way in ((38.5, 'L'), (38.75, 'R'), (75.75, 'R'), (76.75, 'L'),
               (85, 'L'), (85.375, 'R'), (93, 'R'), (93.375, 'L'),
               (101.125, 'R'), (101.5, 'L')):
    e.flicks(m + 1/24, 1/24, way * 3)
save(e, 447, 35)
