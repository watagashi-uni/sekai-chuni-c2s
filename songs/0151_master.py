"""泡沫未来 MASTER"""
from song import *

e = start()
# m38.9375: the left slide feeds the flashing strip 84 ms
# later. Hold through the relay at m39 while the right lifts
# at m39.5. Keep the moving steps at m32-35 as drawn.
save(e, 151, 30)
