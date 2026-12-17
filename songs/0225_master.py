"""エゴロック MASTER"""
from song import *
e = start()
# m20.75. Left releases the curve, then starts the next one
# 133 ms later as right lifts on the separate gold tap.
e.long(20.75, 8, end=True).air = 'AIR'

# m26.75 and 27.25. The two triples alternate hands. Keep
# the outside flick in each, with 267 ms between the two
# lifts by the same hand.
e.air(26.875, 13, 'AUR')
e.air(27.375, 2, 'AUL')

# m58.5 and 59.875. Keep both fields of rapid pulses, the
# first on the right and the second covering the full width.
# m99. Keep the crossed start and later steps as one pair.
save(e, 225, 31)
