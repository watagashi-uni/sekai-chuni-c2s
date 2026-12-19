"""SAN値直葬 APPEND"""
from song import *
e = start()
# 51.9-53: the hit and a bar of nothing: one arm stays up, and no plates
e.split(51.875, 1); e.air(51.875, 13, 'AUR')
e.line(51.875, 1, 53)
# 84: the next flash is only a tick from the full-width release.
# Follow both in one press, without a lift between them.
e.long(84, 8, end=True).air = ''
# 84.25 and 84.5: the right edge stays held. Strike and lift
# on the free part of each real full-width flick.
for m in (84.25, 84.5): e.note(m, 2).width = 11
save(e, 647, 36)
