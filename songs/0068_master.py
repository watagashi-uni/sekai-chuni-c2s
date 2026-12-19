"""ダンスロボットダンス MASTER"""
from song import *

e = start()
# m46: keep the three relays on the joined zigzag. At m50
# the four strokes change hands with a gap across the floor.
# m60-66: keep the expanding blocks and alternating releases.
save(e, 68, 30)
