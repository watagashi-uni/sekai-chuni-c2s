"""モア！ジャンプ！モア！ APPEND"""
from song import *
e = start()
# 59.75-64.5, 93.75-98.5: a TAP with a guide that zigzags across, a trace on it every 1/64, the last
# one flicking up (from 93.75 two at once, one a hand): a SLIDE along the traces (draft sweeps()), which
# drops that flick. The SLIDE's end lifts with AIR, as PJSK has it. 96.5: the left hand flicks up again
# 0.15 s later at 0-8 (96.625): its end keeps no AIR (a hand's AIRs at least 0.25 s apart, as the draft
# thins them); the right hand's does.
for m, keys in ((60, (2,)), (60.5, (13,)), (62, (13,)), (62.5, (2,)), (64, (2,)), (64.5, (13,)),
                (94, (6, 13)), (94.5, (1, 8)), (96, (1, 8)), (96.5, (13,)), (98, (6, 13)), (98.5, (1, 8))):
    for key in keys: e.long(m, key, end=True).air = 'AIR'
# 88.5: a critical flick up over the whole field, then the right half flicks right (88.625) and the left
# half left (88.75). The draft dropped the first AIR (the right hand's are 0.15 s apart), but the left
# hand is free to lift there: it takes 88.5's AIR and comes down for 88.75 (0.3 s), as at 0176 76.5.
e.air(88.5, 8, 'AIR')
# 100.125-102: four holds released right to left, then a burst of traces over 0-12 within 0.02 s:
# one FLK left (draft), going on the way the releases went.

# 2: sustain the central flick over the rest and land on the tap.
e.line(2.75, 5, 3, 4)
# 35: hold both slide releases up to the next chord.
e.line(35.75, 4, 36, 4)
e.line(35.75, 12, 36, 12)
save(e, 99, 30)
