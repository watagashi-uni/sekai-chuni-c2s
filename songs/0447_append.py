"""folern APPEND"""
from song import *
e = start(2)
# 67-74: the right/left CHR + flick beside a run of FLK is an AIR HOLD to that side's next note
for a, k, b in [(67, 13, 67.375), (67.375, 1, 67.75), (68, 1, 68.375), (68.375, 13, 68.75), (69, 1, 69.375), (69.375, 13, 69.75),
              (71, 1, 71.375), (71.375, 13, 71.75), (72, 13, 72.375), (72.375, 1, 72.75), (73, 13, 73.375), (73.375, 1, 73.75)]: e.line(a, k, b, k)
e.line(75.6875, 13, 76)                      # over the hold that follows
e.line(76.6875, 1, 77, 1)
e.line(85, 1, 85.375, 1); e.line(85.375, 13, 85.75, 13)
e.line(93, 13, 93.375, 13); e.line(93.375, 1, 93.75, 1)
# 43: both hands flick and come down together, as the official chart has it: two lines, not one and a trail
e.add('FLK', 43.25, 0, 8); e.kind(43, 1, 'CHR'); e.line(43, 1, 43.25, 1)
# 65.5: the last of the hand-offs before the drop ends in the air
e.kind(65.5, 5, 'CHR'); e.line(65.5, 5, 66)
# 89, 105: no lines. The stairs under them are TAPs (the official chart has FLKs there): they need both hands
# one-lane trace stairs -> TAP stairs, the first an ExTAP. Eight of two keys side by side, which
# is what the game's charts have most; the official chart's sixteen of one key are too small to hit
for a, x, y in [(81.5, 0, 14), (81.75, 0, 14), (97.5, 0, 14), (97.75, 0, 14), (106.5, 14, 0), (106.75, 14, 0)]:
    e.clear(a, a+.249); e.stairs('TAP', a, a+.25, 8, x, y, 2); e.kind(a, x, 'CHR')
e.add('TAP', 97.5, 12, 4)
# 114: five stairs of 2-lane keys, 0.05 s and 0.04 s a step, each starting a little further
# over: 4 keys wide and 2 a step, the starts as far apart as they were
def ramp(tick, beat, count, cell):
    row = lambda t: sorted((n for n in e.c.notes if n.tick == e.t(114) + t), key=lambda n: n.cell)
    e.ramp([(114 + (tick + beat * i) / 384, row(tick + beat * i)[0 if i == 0 else -1].cell) for i in range(count)], cell)
ramp(128, 16, 5, 3); ramp(0, 16, 4, 1); ramp(64, 16, 4, 2); ramp(192, 16, 6, 1); ramp(288, 12, 6, 1)
# the song ends on a hand in the air beside the hold
e.line(114.90625, 14, 117)
# a wide trace beside a held long note: as much as the free hand covers
e.place(10.25, 5, 3, 8); e.place(10.625, 8, 5, 8)
# the rolls on the held keys
for m, k, cell in [(50.25, 12, 10), (50.375, 12, 10)]: e.place(m, k, cell, 3)
for m in (50.3125, 50.4375): e.place(m, 3, 3, 2)
# 66: PJSK's bar before the drop is empty; the beats are there to strike, as in the official chart
for m, cell in ((66.25, 3), (66.5, 6), (66.75, 2), (66.75, 8)): e.add('TAP', m, cell, 3)
save(e, 447, 35)
