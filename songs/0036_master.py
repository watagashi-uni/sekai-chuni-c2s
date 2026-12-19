"""ミラクルペイント MASTER"""
from song import *

e = start()
# m51 and 86: the two ups a twelfth apart use opposite hands.
# The first lift sits on the inside key at m51, outside at m86.
e.air(51+2/3, 7, 'AIR')
e.air(86+2/3, 12, 'AIR')
# m84: pick up the left swipe against the opening right tap.
# The other hand takes the next swipe back through the centre.
e.air(84+1/24, 7, 'AUL')
save(e, 36, 30)
