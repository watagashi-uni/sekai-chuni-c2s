"""初音ミクの消失−劇場版− MASTER"""
from song import *
e = start()
# 23-25: the six little swipes from the middle go outwards. Keep
# both traces in each and the separate attacks on the other side.
# 90 and 98: the three eight-key accents overlap. Take the first
# run R-L-R (keys 10, 4, 7), then the mirror L-R-L (5, 11, 8).
# Even at 240 BPM one hand has 333 ms between its lifts.
e.air(90.5, 10)
e.air(98 + 2/3, 9)

# 102.5: swipe in from the right and then the left. Both actual
# hits stay gold, as does the taper reached just 42 ms later.
e.swipe(102.5, 12, 'L', head='CHR')
e.swipe(102.75, 2, 'R', head='CHR')
e.long(103, 7).ex = True
save(e, 709, 33)
