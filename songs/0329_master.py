"""ヤミナベ!!!! MASTER"""
from song import *
e = start()
# PJSK's MASTER has no traces and no guides; what it draws, it draws with the long notes it judges
# (the snake at 69-71, the counting 1 to 10 at 91-92.75, the lightning bolts at 94.75 and 102.75 between
# two slides that the hands hold at the edges). Those are held as they are, and so is what shakes (35.75
# the two narrowing to the edges, 47.25, 47.75, 48.125, 58.75, 82.125): effects, kept as PJSK draws them.
# 35.75: the second slide's head is struck on keys the hand is holding (critical in PJSK): an ExTAP head.
e.long(35.75, 3).ex = True
# 102.25, 102.5: three flicks at once twice, 0.21 s apart. The draft kept the middle one's AIR at 102.25,
# but the hand that strikes it lifts again with its side at 102.5: only the last is kept.
e.air(102.25, 8, '')
# 67.25: the left hand is on 0-3. The right has to strike 4-7 again
# 65 ms after the wide flick, so keep its accent on the ground.
e.air(67.25, 8, '')
e.kind(67.25, 8, 'CHR')
# 77.25: both hands hold the two slides at the edges (0-3, 8.3-16) when PJSK's flick comes at 4-6:
# the hand that strikes it cannot go up without letting its slide go (hands.py). The accent stays.
e.air(77.25, 4, '')
e.kind(77.25, 4, 'CHR')

# 7: keep both hands up from the slide releases to the next pair of
# hits.
e.line(7+2/3, 5, 8, 0)
e.line(7+2/3, 8, 8, 8)
# 12: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(12.5, 0, 12.875, 4)
# 58: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(58.125, 0, 58.375, 0)

# 13: the right tap rises over the start of the left arc. The left
# lifts as the right starts the next one.
e.air(13, 11)
save(e, 329, 37)
