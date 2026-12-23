"""トラフィック・ジャム MASTER"""
from song import *
e = start()
# 22.875 to 23.4375: both hands go up by turns on their own side, 0.23 s
# or more between two lifts of one hand. Bring back the two that the
# draft took out. 66.625: the first of two double side flicks.
e.air(22.875, 1)
e.air(23.125, 9)
e.air(66.625, 6, 'AUL')
e.air(66.625, 12, 'AUR')

# 12 and 28.5: the phrase ends in a double lift with a rest after it.
# Both hands stay up; each comes down on its next key.
e.line(12, 12, 12.375, 9)
e.line(12, 8, 12.5, 1)
e.line(28.5, 6, 28.875, 4)
e.line(28.5, 13, 28.875, 8)
save(e, 143, 28)
