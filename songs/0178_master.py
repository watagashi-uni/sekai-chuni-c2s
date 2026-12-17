"""にっこり^^調査隊のテーマ MASTER"""
from song import *
e = start()
# m29.875. Right takes the centre swipe, leaving left for
# the full-width answer. The previous left was at 29.625.
e.air(29.875, 10, 'AUR')

# m48.125. Left follows its slide to the centre, right takes
# the edge tap. At 48.5 both hands are free for left, right,
# left on three leftward flicks, 333 ms per hand.
e.long(47.875, 2).air = 'AUR'
e.air(48.5, 2, 'AUL')
e.air(48.625, 7, 'AUL')

# m52, 64 and their mirrors at 81 and 89. Keep the wavy
# strips at full width beside the taps. The little arrows in
# m70 are individual alternating slides, each with a lift.
save(e, 178, 31)
