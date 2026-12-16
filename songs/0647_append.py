"""SAN値直葬 APPEND"""
from song import *
e = start()
# 51.9-53: the hit and a bar of nothing: one arm stays up, and no plates
e.split(51.875, 1); e.air(51.875, 13, 'AUR')
e.line(51.875, 1, 53)
save(e, 647, 36)
