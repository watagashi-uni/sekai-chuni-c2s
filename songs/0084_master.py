"""ジャンキーナイトタウンオーケストラ MASTER"""
from song import *
e = start()
# m20 and 24. One hand follows the zigzag, the other gets
# four ups. Keep the second as well as the outer two: 310 ms
# in, 414 ms out. The third stays down between the last pair.
for m, k in ((20.625, 10), (24.625, 6)):
    e.air(m, k)

# m44. Both halves of the small ring are played, including
# the separate centre stroke and its lift. Keep the changing
# outlines of both sawteeth and the handover at 49.375.
# m60.1875. The outer taps alternate, freeing the opposite
# hand for each of the three centre flicks.
save(e, 84, 31)
