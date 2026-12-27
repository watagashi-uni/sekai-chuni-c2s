"""ホワイトハッピー MASTER"""
from song import *
from draft import approach
e = start()

# 16, 20, 24: the paired outward lifts and the full-width alternating
# side flicks give each hand at least 188 ms before its next attack.
e.air(16.375, 4, 'AUL')
e.air(16.375, 12, 'AUR')
for m in (20, 24): e.air(m, 7, 'AUR')

# 35-39: both hands stay on the keys through the triplets. One follows
# the original strip, the other turns on the guide. Keep the meetings
# in the centre and the separate strike on the left at 39.
e.c.lines.clear()
for a, b, k, end in ((35+1/6, 35.5, 13, 13), (36.5, 37+1/3, 1, 6),
                     (37.5, 37+5/6, 13, 1), (38, 39, 7, 7)):
    e.cut(a, k)
    e.cut(b, end)
e.cut(36, 13)
e.cut(36 + 1/12, 10)
e.glide(5, (35+1/6, 11), (35+1/3, 5), (35.5, 11))
e.glide(5, (36, 11), (36+1/6, 5))
e.glide(5, (36.5, 0), (36+5/6, 11), (37+1/6, 0), (37+1/3, 5))
e.glide(5, (37.5, 11), (37+2/3, 5), (37+5/6, 0))
e.glide(5, (38, 5), (38+1/6, 11), (38.5, 0), (38+5/6, 11), (39, 5))

# 41 and 48.5: share the gold centre cap, keeping both arcs of the loop.
for l in e.c.longs:
    if l.tick in (e.t(41), e.t(48.5)):
        x = 5 if l.at(l.tick + 48)[0] < 5 else 8
        l.points[:9] = approach(l.points[:9], x, 3, e.c.notes)
        l.ex = True

# 47.5: the real centre tap is the attack of the headless hold.
# The previous end is silent. Leave six ticks for the real reattack
# or a held centre finger can swallow even the gold head.
e.long(47, 7).points[-1] = (e.t(47.5) - 6, 7, 2, True)
e.cut(47.5, 7)
e.long(47.5, 7).ex = True
e.kind(47.625, 10, 'CHR')

# 42, 61, 73, 77: carry the up flicks across the rests. Let the pair
# at 73.5 drift to the right and land on separate keys.
e.line(42.125, 12, 42.625, 10)
e.line(61.25, 7, 62, 1)
e.kind(73.5, 7, 'CHR')
e.line(73.5, 1, 73.875, 6)
e.line(73.5, 7, 73.875, 13)
e.kind(77.5, 12, 'CHR')
e.line(77.5, 12, 77.875, 7)

# 65: the outward traces feed a headless hold in 47 ms. Strike once
# in the middle and stop on the edge, preserving the opposite taps.
for m, x in ((65, 0), (65.25, 11)):
    e.cut(m, 7)
    e.clear(m, m + .125, ('FLK',))
    e.drop(m + 3/128, x)
    e.slide((m, 5, 6), (m + 1/32, x, 5), (m + .125, x, 5))

# 33: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(33.5, 11, 33.875, 8)
# 47: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(47, 0, 47.25, 0)
# 62-66: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x in ((62.25, 11), (63.25, 0), (64.25, 11), (64.75, 11), (66.25, 11)):
    e.line(m, x, m+0.25, x)
# 72 and 74: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x in ((72.5, 0), (74.5, 11)):
    e.line(m, x, m+0.25, x)
save(e, 651, 30)
