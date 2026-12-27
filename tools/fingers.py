"""Says how a good player would play a c2s: which hand, and which fingers.

  fingers.py chart.c2s [--from M] [--to M]    a line a time: L食 3-6  R中 9-12 ...
  fingers.py --stats chart.c2s ...            share of the hands, fast runs, 出张, one-hand trills

拇 食 中 环 小: thumb, index, middle, ring and little finger. * is a note struck with
the hands crossed (出张), = a long note that is held, | a wide key both hands may strike.

hands.py finds whether two hands can play a chart. Here the same search also counts
what a way costs a player (Comfort), so that of all the ways inside the limits it
takes the one that feels natural: hands on their own sides, in turn, a swipe or a rub
by one of them, long notes that pass each other swapped (Slide换手); then each hand's
fingers are chosen by dynamic programming (fingering()). Times are in seconds and places in keys all through.
"""
import argparse
import bisect
import itertools
from dataclasses import dataclass, field
from c2s import RES, load_c2s
from hands import BEAM as PLAIN, HAND, SLIDE_AREA, UP, WIDE, play

THUMB, INDEX, MIDDLE, RING, LITTLE = 1, 2, 3, 4, 5
NAMES = {THUMB: '拇', INDEX: '食', MIDDLE: '中', RING: '环', LITTLE: '小'}


@dataclass
class Touch:
    tick: int            # when it is struck
    end: int             # == tick, or the tick a long note ends
    cell: float          # at the head
    width: float
    kind: str            # TAP CHR FLK HLD SLD AIR
    hand: int            # 0 left, 1 right
    fingers: tuple       # finger numbers that touch it, the one that leads first, () for an AIR made by the arm
    air: str = ''        # '' or AIR AUL AUR ADW ADL ADR
    crossed: bool = False    # 出张: struck with the hands crossed, or well beyond the other hand
    both: bool = False       # a wide key that both hands may strike
    held: list = field(default_factory=list)   # long notes: [(from tick, hand, fingers), ...]
    source: object = None    # the Note / Long of the chart


@dataclass
class Performance:
    touches: list        # sorted by (tick, cell)
    lifts: list          # (tick, hand)
    broken: list         # as hands.play() returns
    tight: list


# ---- hands ----

BEAT = RES // 4
BEAM = 12            # ways kept at each time: 24 change the hand of one note in a hundred or fewer
AGAIN = 0.2          # seconds: a finger that strikes again sooner than this has to hurry
RISE = 0.3           # the same for a hand that went up in between
HOME = (4.0, 12.0)   # where the hands rest
COVER = 2.0          # keys to either side of the middle of a hand that its fingers reach without moving it
APART = 1.5          # keys between the fingers of the two hands, so that they are not in each other's way
CROSS = 0.25         # of jam(): a key further across
MOST = 4.5           # and the most it can be
ACROSS = 1.5         # of jam(), a second: long notes held with the arms crossed
PRESENT = 0.4        # seconds a hand still counts as being where it struck last
CHORD = 1.2          # two notes at once by one hand
GONE = 0.5           # of jam(): across a hand that has just let go of a long note
STAY = 0.4           # of jam(): where the hand is across already
ASTRIDE = 1.0        # and they lie to both sides of the middle, while the other hand strikes nothing
IDLE = 0.6           # or anywhere, but the other hand has nothing to do
BUSY = 1.2           # a key struck by a hand that holds long notes
BOTH = 5.0           # a second: one hand holds two while the other does nothing
PARTED = 0.5         # a key that two long notes in one hand move apart meanwhile
NEARER = 2.0         # of two notes at once by one hand, one lies where the other, free one is
PAIRS = 0.12         # seconds from one such pair to the next that are quick
LIFTED = 0.45        # of hurry(): on the floor again just after an AIR
PASSED = 5.0         # a long note that goes on to the other hand, one that lies still
LANDED = 2.0         # the same where that hand strikes on it just now
CAUGHT = 6.0         # or where it comes over to that hand's side
SWAPPED = 0.5        # two that lie over each other: each hand goes on with the other's (Slide换手)
JUMP = 1.2           # a key, off the end of a long note to a strike at the same time, further than NEXT
NEXT = 3.0           # keys from the middle of one key to the middle of the next that the next finger reaches
JACK = 0.7           # of hurry(): the same key again
TWICE = 0.6          # of that: only twice, not a row of them
ROLL = 0.23          # of hurry(): on to a neighbouring key with the next finger
LEAP = 0.1           # a key, to strike further off than the fingers reach
HURRIED = 4.0        # a leap that is only just possible (tight)
UNUSED = 0.3         # to strike beside a long note while the other hand has been doing nothing
FAR = 8.0            # keys further off that double what it costs to be quick
MOVE = 0.1           # a key the hand moves
TRILL = 0.2          # of hurry(): back and forth between the fingers of one hand
SWEEP = 0.03         # seconds from key to key that are no longer struck one by one (米粒大划)
SWIPE = 0.04         # seconds from flick to flick one way that are one swipe, from what it leaves to a long note it ends on
FLUNG = 5            # keys further on that a flick may throw the hand to a long note
SPAN = 6             # keys that three fingers strike one after the other without moving the hand
STEP = 1.5           # keys between two notes, edge to edge, that neighbouring fingers strike in turn
ALOFT = 0.12         # seconds between two AIR lines that a hand does not come down for
AWAY = 2.0           # a key struck by the hand that keeps an AIR line up, while the other one is on the floor
LIFTS = 7.0          # an up-AIR struck by a hand that holds a long note: the other one has to go up for it
# Motions of one hand, as the keys come (motions()):
TRAIN = 0.16         # seconds from flick to flick at one place, or drifting, that are rubbed (搓)
RUB = 0.0675         # the same for any strikes: 4 frames
RUBBED = 0.15        # each of them, for the hand that rubs
HANDED = 2.5         # the rest of it left to the other hand
CLAIMED = 1.2        # a long note that the other hand's swipe ends on
DRAGGED = 0.8        # the same in a quick stair of keys wide enough to roll with the fingers of both hands
NARROW = 2.5         # keys: narrower ones as quick are not struck but dragged over (米粒大划)
BROAD = 5            # keys: narrower ones struck in one place are only rubbed by a hand while the other one is busy, and slower than DRAG all under WIDE and all that move on
ALONG = 0.5          # of what it costs a hand to be on the other half or across, while a motion takes it there
ALSO = 1.0           # another key, or another run in turn with it, by the hand that rubs
CIRCLE = 2.5         # the up-flick and the key with a down-AIR beside it by a hand each (布)
SHARED = 0.8         # a key of a trill on one side by the hand that is busy at the other side
# Two long notes that meet in the middle, held by one hand while the other one strikes both sides (posts()):
ROUND = 0.2          # seconds from a key at one side to one at the other that one hand has time for
KEYS = 3             # so many keys between them, for the hand that holds
SPLIT = 12.0         # a second: each hand holds one of them all the same
CROSSING = 0.3       # of what it costs the other hand to be on the far side or across
MIDST = 4.0          # a key in the middle struck by that hand
ASIDE = 4.0          # one at a side struck by the hand that holds
RELAY = 10.0         # they go on to the other hand on the way


def hurry(dt, limit=AGAIN, most=14.0):
    """0 from `limit` up, then steeply more: 0.8 at 0.15 s, 3 at 0.1, 5 at 0.083."""
    return 0.0 if dt >= limit else min(most, (limit / max(dt, 0.01)) ** 2 - 1)


def same(a, b, p, q, near=4):
    """Whether keys a-b and p-q are one place to strike. With their middles two keys or more apart
    (near: twice that) they are not, though they share some: the next finger strikes there."""
    return min(b, q) - max(a, p) >= 0.5 * min(b - a, q - p) and abs(a + b - p - q) < near


def jam(left, right):
    """What it costs that these keys (a, b) are struck by the left and the right hand at one
    time: nothing side by side, more the further the hands are across each other."""
    room = right[1] - left[0] - 1   # the left hand on the left end of its key, the right hand on the right end
    if room >= APART: return 0.0
    return (APART - room) * 1.1 if room > -1 else min(MOST, 1.1 * (APART + 1) + (-1 - room) * CROSS)


def spread(gap):
    """What it costs one hand to be at two places so many keys apart, edge to edge."""
    return 0.5 * max(0, gap - 2) + 2.0 * max(0, gap - 4)


def leap(a, b, p, q):
    """Keys from where a hand strikes the key a-b, about its middle, to where it strikes p-q."""
    m, n = min((b - a) / 2, 3), min((q - p) / 2, 3)
    return max(0.0, a + m - q + n, p + n - b + m)


def off(d, dt):
    """What it costs a hand to strike d keys (leap()) away, dt seconds after it let go of a long note."""
    return JUMP * (d - NEXT) * max(0.0, 1 - dt / 0.15) if d > NEXT else 0.0


def motions(chart):
    """What one hand does in one go, whatever each key of it would cost.

    links: {(tick, a, b): (how, seconds, (a, b) of the strike it goes on from)}, how:
      'rub'    flicks (or very fast wide keys) at one place, or drifting: the hand stays on them and rubs (搓)
      'taps'   the same of narrower keys, which a hand only does while the other one is busy
      'drag'   a run to one side of flicks or narrow keys, that it drags over; 'roll': of wider keys
      'trill'  two places in turn at one side, while the other hand is busy further off than it reaches
      'swipe', 'fling'  flicks one way off a key or a long note (swipes())
    circles: {(tick, a, b): (a, b)}: an up-flick and the key with a down-AIR beside it, each the
    other's: the hand comes down on one and leaves over the other (布). And the flicks swipes() names, and posts()."""
    known = {}
    sec = lambda t: known[t] if t in known else known.setdefault(t, chart.seconds(t))
    rows, circles = {}, {}
    for n in chart.notes:
        if n.kind != 'AIR': rows.setdefault(n.tick, []).append((n.cell, n.cell + n.width, n.kind == 'FLK', n.air))
    for t, row in rows.items():
        for a, b, flick, air in row:
            if flick and air in UP:
                for p, q, _, other in row:
                    if other[:2] == 'AD' and 0 <= max(p - b, a - q) <= 1 and max(b, q) - min(a, p) <= HAND: circles[t, a, b], circles[t, p, q] = (p, q), (a, b)
    ticks, back, size = sorted(rows), {}, {}
    for i, t in enumerate(ticks):
        for a, b, flick, _ in rows[t]:
            j, found = i - 1, None
            while j >= 0:
                dt = sec(t) - sec(ticks[j])
                if dt > (TRAIN if flick else RUB): break
                best = None
                for p, q, before, _ in rows[ticks[j]]:
                    if dt > RUB and not before or max(b - a, q - p) > 2 * min(b - a, q - p): continue
                    on = min(b, q) - max(a, p)
                    if not flick and not before and leap(a, b, p, q) > 4.5: continue   # (keys to strike, each too far on)
                    d = (a + b > p + q) - (a + b < p + q)
                    narrow = max(b - a, q - p) <= NARROW
                    last = back.get((ticks[j], p, q))
                    if on >= 0.5 * min(b - a, q - p):
                        small = min(b - a, q - p)
                        how = 'rub' if flick or before or (small >= BROAD if dt <= DRAG else small >= WIDE and abs(a + b - p - q) <= 2 * STEP) else 'taps'
                    elif on >= -1 and dt <= (AGAIN * 0.65 if flick and before else 1.2 * DRAG if narrow else DRAG) and (last is None or last[3] in (0, d)): how = 'drag' if flick and before or narrow else 'roll'
                    else: continue
                    if best is None or on > best[0]: best = on, (how, sec(ticks[j]), (p, q), d if how in ('drag', 'roll') else 0, (ticks[j], p, q))
                if best and (found is None or best[1][0] in ('rub', 'taps')): found = best[1]
                if found and found[0] != 'roll': break   # (a key of the same place just before that goes before a neighbour)
                j -= 1
            if found: back[t, a, b] = found
    for k in sorted(back): size[k] = size.get(back[k][4], 1) + 1
    whole = {}   # how long a run gets, by its last strike's
    for k in sorted(back, reverse=True): whole[back[k][4]] = whole.get(k, size[k])
    links = {k: v[:3] for k, v in back.items() if whole.get(k, size[k]) >= (3 if v[0] in ('drag', 'roll') else 4)}
    more, flung = swipes(chart, sec)
    for k, v in more.items():
        if links.get(k, ('roll',))[0] == 'roll': links[k] = v
    for k, v in trills(chart, sec).items(): links.setdefault(k, v)
    return links, circles, flung, posts(chart, sec)


def swipes(chart, sec):
    """links of motions() for quick flicks one way, each beside the last ('swipe'): from the key or the end of a long note
    they leave to a long note they end on, which may lie further off ('fling'). And [(tick, (a, b))]: those that leave
    an up-AIR, which the hand touches as it goes up."""
    rows = {}
    for n in chart.notes:
        if n.kind != 'AIR': rows.setdefault(n.tick, []).append((n.cell, n.cell + n.width, 'flick' if n.kind == 'FLK' else 'key', n.air in UP))
    for l in chart.longs:
        if l.kind == 'GUIDE': continue
        for t, what, up in ((l.tick, 'head', False), (l.last, 'end', l.air in UP)):
            c, w = l.at(t)
            rows.setdefault(t, []).append((c, c + w, what, up))
    ticks, links, way, flung = sorted(rows), {}, {}, {}
    for i, t in enumerate(ticks):
        for a, b, what, _ in rows[t]:
            if what not in ('flick', 'head'): continue
            best, j = None, i - 1
            while j >= 0 and sec(t) - sec(ticks[j]) <= SWIPE:
                for p, q, before, up in rows[ticks[j]]:
                    d, gap = a + b - p - q, max(a - q, p - b)
                    if before == 'head' or what == 'head' and before != 'flick' or not d or d * way.get((ticks[j], p, q), d) < 0 or gap > (FLUNG if what == 'head' else 1): continue
                    rank = before == 'end', gap > 1, i - j, abs(d)
                    if best is None or rank < best[0]: best = rank, ('fling' if gap > 1 else 'swipe', sec(ticks[j]), (p, q)), d, up or (ticks[j], (p, q)) in flung
                j -= 1
            if best:
                links[t, a, b], way[t, a, b] = best[1:3]
                if best[3] and what == 'flick': flung[t, (a, b)] = True
    return links, list(flung)


def passing(longs, keys):
    """Ticks at which two long notes held at a time pass each other; keys(i, t): where long note i is."""
    out, moving = set(), [i for i, l in enumerate(longs) if l.kind != 'GUIDE']
    for k, i in enumerate(moving):
        for j in moving[k + 1:]:
            if longs[j].tick >= longs[i].last: break
            if longs[i].kind != 'SLD' and longs[j].kind != 'SLD': continue
            last = near = None   # which lay left when they were two keys apart; since then the tick they were nearest
            for t in range(longs[j].tick, min(longs[i].last, longs[j].last) + 1, 12):
                d = (sum(keys(j, t)) - sum(keys(i, t))) / 2
                if near is None or abs(d) < near[0]: near = abs(d), t
                if abs(d) < 2: continue
                if last and last * d < 0: out.add(near[1])
                last, near = d, None
    return out


def posts(chart, sec):
    """[(from tick, to tick, {long notes})]: two long notes lie over the two halves and meet in the middle, and keys to
    both sides go up. No hand that holds one can do those, so one holds both, where they meet, and strikes what comes
    there, while the other one goes from side to side for all the rest (TECHNOPOLIS 2085)."""
    longs, seen = [(i, l) for i, l in enumerate(chart.longs) if l.kind != 'GUIDE' and l.last - l.tick >= RES // 2], {}
    for i, l in longs:
        for j, m in longs:
            if i == j: continue
            for t in range(max(l.tick, m.tick), min(l.last, m.last) + 1, 12):
                (a, w), (b, u) = l.at(t), m.at(t)
                if a < b and abs(a + w - b) <= 2 and 12 <= a + w + b <= 20 and min(w, u) >= 4: seen.setdefault(t, set()).update((i, j))
    if not seen: return []
    spans = []
    for t in sorted(seen):
        if spans and t - spans[-1][1] <= BEAT // 2: spans[-1][1] = t; spans[-1][2] |= seen[t]
        else: spans.append([t, t, set(seen[t])])
    out = []
    for start, end, pair in spans:
        if end - start < RES // 2: continue
        keys = [(n.tick, n.cell, n.cell + n.width, n.air in UP) for n in chart.notes if n.kind != 'AIR' and start <= n.tick <= end]
        for i, l in longs + [(i, l) for i, l in enumerate(chart.longs) if l.kind != 'GUIDE' and l.last - l.tick < RES // 2]:
            if i in pair: continue
            for t, up in ((l.tick, False), (l.last, True)):
                a, w = l.at(t)
                if start <= t <= end and (not up or l.air in UP): keys.append((t, a, a + w, up))
        middle = [t for t, a, b, up in keys if not up and min(b, 9) - max(a, 7) >= 1]
        sides = sorted({(t, a + b >= 16, up) for t, a, b, up in keys if up or min(b, 9) - max(a, 7) < 1})
        runs = [[start, None, []]]   # from, to, which sides go up: as long as one hand gets there in time
        for k, (t, side, up) in enumerate(sides):
            if k and side != sides[k - 1][1] and sec(t) - sec(sides[k - 1][0]) < ROUND:
                runs[-1][1] = sides[k - 1][0]
                runs.append([t, None, []])
            if up: runs[-1][2].append(side)
        runs[-1][1] = end
        out += [(a, b, pair) for a, b, ups in runs if len(set(ups)) == 2 and sum(a <= t <= b for t in middle) >= KEYS]
    return out


def trills(chart, sec):
    """links of motions() for six keys or more back and forth between two places at one side, while the
    other hand strikes or holds so far to the other side that it cannot reach the nearer of the two from there."""
    rows = {}
    for n in chart.notes:
        if n.kind != 'AIR': rows.setdefault(n.tick, []).append((n.cell, n.cell + n.width))
    longs = [l for l in chart.longs if l.kind != 'GUIDE']
    for l in longs: rows.setdefault(l.tick, []).append((l.points[0][1], sum(l.points[0][1:3])))
    ticks, used, out = sorted(rows), set(), {}
    for i, t in enumerate(ticks):
        for x in rows[t]:
            if (t, *x) in used or i + 1 == len(ticks): continue
            for y in rows[ticks[i + 1]]:
                a, b = min(x[0], y[0]), max(x[1], y[1])
                if b - a > HAND or min(x[1], y[1]) > max(x[0], y[0]): continue
                run, j = [(t, *x)], i   # it may drift: each key is the last but one again
                p, q = y, x
                while j + 1 < len(ticks) and sec(ticks[j + 1]) - sec(ticks[j]) <= AGAIN * 0.65:
                    on = [k for k in rows[ticks[j + 1]] if same(*k, *p) and min(k[1], q[1]) <= max(k[0], q[0])]
                    if not on: break
                    j += 1; run.append((ticks[j], *on[0])); p, q = q, on[0]
                if len(run) < 6: continue
                mine = set(run)
                rest = [k for u in ticks[i + 1:j] for k in rows[u] if (u, *k) not in mine]
                few = len(rest) < max(2, len(run) / 6)
                for l in longs:
                    if l.tick <= t and l.last >= ticks[j]: rest += [(c, c + w) for c, w in (l.at(t), l.at(ticks[j]))]; few = False
                if few: continue
                near = lambda side: [k for k in (x, y) if (k[0] == a) == (side < 0)][0]
                if all(k[0] >= b for k in rest) and max(k[1] for k in rest) - near(1)[0] > HAND or all(k[1] <= a for k in rest) and near(-1)[1] - min(k[0] for k in rest) > HAND:
                    used |= mine
                    for u, v in zip(run, run[1:]): out[v] = 'trill', sec(u[0]), u[1:]
                break
    return out


def staggered_releases(chart):
    """Two hands can lift a few ticks apart. When a second strip
    releases into its own AIR line beside the first, keep the lift
    on the hand that held that strip (怪獣になりたい APPEND m13)."""
    lines = [l for l in chart.lines if l.target in ('HLD', 'SLD')]
    out = set()
    for l in lines:
        t, x, w = l.points[0][:3]
        for other in lines:
            u, a, v = other.points[0][:3]
            if u < t < other.points[-1][0] and (x+w <= a or a+v <= x):
                out.add((t, x, x+w))
                break
    return out


class Comfort:
    """The soft costs of hands.play(). For each hand it remembers: x (the middle of the
    hand), hits (its last three times: when, (a, b), FLK or not, each key), up (when it last went up),
    line (until when it keeps an AIR line), holds (the long notes it holds), took (when it
    last took one over from the other hand), left (when it last let go of one, and where: all that ended then)."""

    def __init__(self, chart, rough=(), motion=None, saved=None):
        """rough: (from tick, to tick) where it stays out of it. saved: of a search as wide that was
        the same up to the first of these (see save())."""
        self.rough, self.plain = rough, False
        self.longs, self.path, self.swings, self.drifts, self.grips, self.seconds = chart.longs, {}, {}, {}, {}, chart.seconds
        self.now = self.before = 0.0
        self.asked = None
        self.saved, self.first, self.next = {}, saved or {}, 0
        self.links, self.circles, self.flung, self.posts = motion or motions(chart)
        self.separate = staggered_releases(chart)
        self.rising = {}   # AIR lines by the tick they start at: a, b, when they end
        for l in chart.lines:
            t, c, w = l.points[0][:3]
            self.rising.setdefault(t, []).append((c, c + w, chart.seconds(l.points[-1][0])))

    def save(self, t, states):
        """The ways hands.play() has kept when it comes to tick t: now and then, to go on from there."""
        if t >= self.next: self.saved[t], self.next = (states, self.now), t + RES

    def resume(self):
        """(tick, ways kept) to begin with, or None."""
        known = [t for t in self.first if t < min(a for a, _ in self.rough)] if self.rough else []
        if not known: return None
        states, self.now = self.first[max(known)]
        return max(known), states

    def start(self): return tuple((x, (), -9.0, -9.0, (), -9.0, None) for x in HOME)

    def key(self, memory):
        return () if self.plain else tuple((round(x), tuple((h[0], h[1]) for h in hits[-2:]), up, line > 0 and line) for x, hits, up, line, *_ in memory)

    def keys(self, i, t):
        """(a, b) of long note i at t."""
        if (i, t) not in self.path:
            c, w = self.longs[i].at(t)
            self.path[i, t] = (c, c + w)
        return self.path[i, t]

    def post(self, t):
        """The long notes of posts() that one hand should hold at t, or nothing."""
        return next((pair for a, b, pair in self.posts if a <= t <= b), ()) if self.posts else ()

    def swing(self, i, t):
        """Keys a second that long note i moves at t, there and back counted: a zigzag stands still at no turn."""
        if (i, t) not in self.swings:
            l = self.longs[i]
            a, b = max(t - 24, l.tick), min(t + 24, l.last)
            x, y, z = (c + w / 2 for c, w in (l.at(a), l.at(t), l.at(b)))
            self.swings[i, t] = (abs(y - x) + abs(z - y)) / max(self.seconds(b) - self.seconds(a), 0.01)
        return self.swings[i, t]

    def drift(self, i, t):
        """Keys a second that long note i is on its way to the right at t."""
        if (i, t) not in self.drifts:
            l = self.longs[i]
            a, b = max(t - 24, l.tick), min(t + 24, l.last)
            self.drifts[i, t] = (sum(self.keys(i, b)) - sum(self.keys(i, a))) / 2 / max(self.seconds(b) - self.seconds(a), 0.01)
        return self.drifts[i, t]

    def passed(self, i, t, side, mine):
        """What it costs that this hand takes over long note i at t from the other one."""
        a, b = self.keys(i, t)
        if self.posts and i in self.post(t): return RELAY
        if any(min(st[1], b) - max(st[0], a) >= 2 for st in mine): return LANDED
        cost, d = PASSED + min(3.0, 0.1 * self.swing(i, t)), 1 if side else -1
        return min(cost, CAUGHT) if self.drift(i, t) * d > 4 and (a + b - 16) * d > -6 else cost

    def prepare(self, ev):
        """Adds to hands.requirements() where two long notes pass each other, for the hands to swap them, and
        marks the flicks that a hand going up touches on its way (as those AIR lines rise from)."""
        for t in passing(self.longs, self.keys): ev.setdefault(t, {'strike': [], 'end': [], 'up': 0, 'airspan': []})
        for t, keys in self.flung: ev[t]['strike'] = [st[:5] + (True,) if st[:2] == keys else st for st in ev[t]['strike']]

    def grip(self, l, r, t):
        """(what holding these long notes costs a second, the hand that holds two while the other one holds none, what
        it costs for how they lie across, and for how fast two that one hand holds alone move apart)."""
        each, alone, parting, K = 0.0, None, 0.0, [list(dict.fromkeys(self.keys(i, t) for i in holds)) for holds in (l, r)]   # (a stack in one place is one)
        for side, own in enumerate(K):
            if len(own) > 1: own = [k for k in own if not any(o != k and k[0] <= o[0] and o[1] <= k[1] for o in own)]   # one round another is no more to hold
            if len(own) > 1:
                each += spread(max(k[0] for k in own) - min(k[1] for k in own)) * 3
                if K[1 - side]: each += 1.0
                else:
                    alone = side
                    for i, j in itertools.combinations((l, r)[side], 2):
                        d, v = sum(self.keys(j, t)) - sum(self.keys(i, t)), self.drift(j, t) - self.drift(i, t)
                        if d * v >= 0: parting = max(parting, min(abs(v), 40.0))
        return each, alone, ACROSS * max(jam(p, q) for p in K[0] for q in K[1]) if l and r else 0.0, PARTED * parting

    def ways(self, t, strikes, ways):
        """Of many keys at once each hand takes those on one side."""
        self.plain = any(a <= t <= b for a, b in self.rough)
        if len(strikes) < 4 or self.plain: return ways
        if strikes is not self.asked:
            self.asked, n = strikes, len(strikes)
            order = sorted(range(n), key=lambda k: strikes[k][0] + strikes[k][1])
            self.found = []
            for left, cut in itertools.product((0, 1), range(n)):
                way = [0] * n
                for k, i in enumerate(order): way[i] = left if k < cut else 1 - left
                self.found.append(tuple(way))
        return self.found

    def step(self, memory, t, s, strikes, way, start, hands, tight, plain):
        """(what this way costs, what to remember) after hands.play() has put `strikes` on the hands as
        `way` says: start, hands: before and after; plain: what it costs without Comfort."""
        cost = tight * HURRIED
        out, along = [], 0.0
        lines = self.rising.get(t)
        if s != self.now: self.now, self.before = s, self.now
        now = ([], [])
        for st, side in zip(strikes, way): now[side].append(st)
        # a hand up on an AIR line, or just off one and down on nothing since: it does the other one's AIRs as well
        aloft = [not mine and (k[3] > s or not k[1] or k[1][-1][0] <= k[2]) if k[3] > s - ALOFT else False for k, mine in zip(memory, now)]
        swapped = False   # the arms are crossed already: the right hand's long note lies left of the left hand's
        if start[0].holds and start[1].holds:
            (a, b), (p, q) = self.keys(start[0].holds[0], t), self.keys(start[1].holds[0], t)
            swapped = a + b > p + q + 4 and a >= q - 1
        taken = [[i for i in hand.holds if i not in k[4] and self.longs[i].tick < t] if hand.holds != k[4] else () for hand, k in zip(hands, memory)]   # from the other hand
        for side in (0, 1):
            x, hits, up, line, held, took, left = memory[side]
            hand = hands[side]
            mine = now[side]
            if hand is start[side] and not (mine or held or hand.holds or lines): out.append(memory[side]); continue   # it does nothing
            holds = start[side].holds
            above = aloft[1 - side]
            for i in held:
                if self.longs[i].last <= t:   # it lets go of this one now: it is there
                    a, b = self.keys(i, t)
                    x = min(max(x, a + 0.5), b - 0.5)
                    left = (s, (a, b)) + (left[1:] if left and left[0] == s else ())
                    if mine and not (holds and (now[1 - side] or start[1 - side].holds)): cost += max(off(leap(a, b, *st[:2]), 0) for st in mine)   # (one that holds others beside a busy one does not go: another finger strikes)
            if mine: cost += self.strike(side, mine, holds, memory, now, t, s, swapped)
            if mine or hand.holds:
                # the hand moves no further than it must for its fingers to reach
                lo, hi = -99.0, 99.0
                for a, b in [st[:2] for st in mine] + [self.keys(i, t) for i in hand.holds]:
                    c = b - 0.5 if x > b - 0.5 else a + 0.5 if x < a + 0.5 else x
                    if c - COVER > lo: lo = c - COVER
                    if c + COVER < hi: hi = c + COVER
                to = (lo + hi) / 2 if lo > hi else lo if x < lo else hi if x > hi else x
                new = taken[side]
                if new:
                    took = s
                    if taken[1 - side]: cost += SWAPPED / 2
                    else:   # (several at once: the hand goes over once; not back and forth)
                        costs = [self.passed(i, t, side, mine) for i in {self.keys(i, t): i for i in new}.values()]
                        cost += max(costs) + ALSO * (len(costs) - 1) + (2.0 if s - memory[1 - side][5] < PRESENT else 0.0)
                if hits and (mine and not holds or new and not held and not mine):
                    cost += abs(to - x) * MOVE * min(2.0, 0.2 / max(s - hits[-1][0], 0.03))
                x = to
            if mine:
                a, b = mine[0][:2] if len(mine) == 1 else (min(st[0] for st in mine), max(st[1] for st in mine))
                hits = hits[-2:] + ((s, (a, b), all(st[4] == 'FLK' for st in mine), tuple(st[:2] for st in mine)),)
            if lines:
                rose = [(st[0], st[1]) for st in mine] + [self.keys(i, t) for i in held if self.longs[i].last <= t]
                for a, b, until in lines:
                    if not any(p < b and a < q for p, q in rose): continue
                    if above and ((t, a, b) not in self.separate or hand.holds): along = max(along, until)
                    else: line, up = max(line, until), s
            flicks = any(st[2] in UP for st in mine)
            if flicks and above: pass
            elif hand.air > s and hand.air > start[side].air or flicks and not hand.holds:
                up = s
                cost += 0.1
            elif flicks and hand.air <= s: cost += LIFTS   # it holds a long note: the other hand has to go up for it
            out.append((x, hits, up, line, hand.holds, took, left))
        if along: out = [k[:3] + (max(k[3], along),) + k[4:] if up else k for k, up in zip(out, aloft)]
        # what they hold, for as long as they do
        l, r = hands[0].holds, hands[1].holds
        if l and r or len(l) > 1 or len(r) > 1:
            if (l, r, t) not in self.grips: self.grips[l, r, t] = self.grip(l, r, t)
            each, alone, across, parting = self.grips[l, r, t]
            pair = self.post(t)
            if pair:
                if any(i in pair for i in l) and any(i in pair for i in r): each += SPLIT
                elif alone is not None: alone = None   # (that is how it is meant to be)
            if alone is not None:
                there = out[1 - alone]
                idle = there[3] <= s and (not there[1] or s - there[1][-1][0] >= PRESENT)
                each += (BOTH if idle else 1.0) + parting * (0.4 if now[1 - alone] else 1.0)
            cost += min(s - self.before, 0.2) * (each + across)
        return plain if self.plain else cost, (out[0], out[1])

    def strike(self, side, mine, holds, memory, now, t, s, swapped=False):
        """What it costs this hand to strike these keys now."""
        x, hits, up, line, _, _, left = memory[side]
        _, others, _, other_line, other_holds, _, other_left = memory[1 - side]
        cost = 0.0
        keys = [st[:2] for st in mine]
        a, b = keys[0]
        flick = mine[0][4] == 'FLK'
        if len(keys) > 1:
            keys.sort()
            a, b = keys[0][0], max(k[1] for k in keys)
            flick = all(st[4] == 'FLK' for st in mine)
        rough, alone = 1.0, 1
        # several keys at once (notes on top of each other are one)
        if len(keys) > 1:
            alone = 1 + sum(q[0] >= max(k[1] for k in keys[:i + 1]) for i, q in enumerate(keys[1:]))
            circle = len(keys) == 2 and self.circles.get((t, *keys[0])) == keys[1]
            if not circle: cost += CHORD * (alone - 1) + spread(max(k[0] for k in keys) - min(k[1] for k in keys))
            if alone > 1 and not circle and not now[1 - side] and not other_holds and other_line <= s:
                free = 1.0 if not others else min(1.0, max(0.0, s - others[-1][0] - 0.1) / 0.1)
                cost += free * IDLE + (ASTRIDE if free > 0.2 and sum(keys[0]) < 16 < sum(keys[-1]) else 0.0)
                if others and s - others[-1][0] < PRESENT:
                    # (quick pairs of keys side by side go to the hands in turn, a pair each)
                    cost += NEARER * (1.0 if s - others[-1][0] > PAIRS else min(1.0, max(k[0] for k in keys) - min(k[1] for k in keys))) * max(0.0, 1 - min(leap(*keys[0 if side else -1], *k) for k in others[-1][3]) / NEXT)
            elif alone > 1 and not circle and not now[1 - side] and other_holds: cost += IDLE   # (it holds a long note, but could take one of them)
        if self.circles:
            for k in keys:
                if self.circles.get((t, *k), keys[0]) not in keys: cost += CIRCLE / 2
        # beside the long notes it holds: so much a key, however many it holds
        pair = self.post(t)
        post = sum(i in pair for i in holds) > 1 if pair else False
        rounds = not post and sum(i in pair for i in other_holds) > 1 if pair else False
        if rounds: cost += MIDST * sum(st[2] not in UP and min(st[1], 9) - max(st[0], 7) >= 1 for st in mine)
        if post: cost += 0.2 * alone + ASIDE * sum(min(st[1], 9) - max(st[0], 7) < 1 for st in mine)
        elif holds:
            far = [max(a - q, p - b) for p, q in [self.keys(i, t) for i in holds] if q - p < WIDE or not all(u < q and p < v for u, v in keys)]   # (struck on a wide one: anywhere over it)
            cost += BUSY * alone + spread(max(far)) + min(2.5, 0.05 * max(self.swing(i, t) for i in holds)) if far else 0.2
            if far:
                rough = 1.2
                if not now[1 - side] and not other_holds and other_line <= s: cost += UNUSED * (1.0 if not others else min(1.0, max(0.0, s - others[-1][0] - 0.1) / 0.1))
        # a motion it goes on with, or takes over
        going, two = None, False
        if self.links:
            for st in mine:
                link = self.links.get((t, st[0], st[1]))
                if not link: continue
                how, when, k = link
                if how == 'taps':
                    if not (other_holds or now[1 - side] or other_line > s or others and s - others[-1][0] < 0.1 and k not in others[-1][3]): continue
                    how = 'rub'
                if any(h[0] == when and k in h[3] for h in hits) or left and left[0] == when and k in left[1:]:
                    if how != 'trill': going = how; two = two or bool(hits) and hits[-1][0] > when   # (it has struck something else in between)
                elif how == 'fling': pass
                elif any(h[0] == when and k in h[3] for h in others) or other_left and other_left[0] == when and k in other_left[1:]:
                    cost += {'roll': DRAGGED, 'trill': SHARED}.get(how, (CLAIMED if st[3] is not None else HANDED) * (0.3 if how == 'swipe' and other_holds else 1.0))
            if going and (alone > 1 or two): cost += ALSO
        # its own half
        for u, v in keys:
            mid = min((v - u) / 2, 2.5)   # it strikes a wide one towards its own side
            far = u + mid - 8 if side == 0 else 8 - v + mid
            if far > 0: cost += 0.25 * far * (CROSSING if rounds else ALONG if going else 1.0)
            elif far == 0 and side == 0: cost += 0.02
        # again so soon
        if going: cost += RUBBED * rough
        elif hits:
            dt = s - hits[-1][0]
            _, (pa, pb), _, places = hits[-1]
            if left and left[0] > hits[-1][0]: (pa, pb), places = left[1], left[1:]   # (a slide has taken it there)
            jack = lambda places: any(same(*k, *q, 4 if len(keys) == len(places) == 1 else 99) for k in keys for q in places)   # (the next finger is not free in a chord)
            if dt < AGAIN:
                if jack(places):
                    again = hurry(dt) * ((0.25 if hits[-1][2] else 0.5) if flick else JACK)
                    if len(hits) < 2 or s - hits[-2][0] > 0.35 or not jack(hits[-2][3]): again *= TWICE
                else:
                    gap = max(a - pb, pa - b, leap(a, b, pa, pb) - 4)   # (wide ones may lie further apart than their edges)
                    if gap > STEP: again = 0.5 * hurry(dt, most=10.0) * (1 + gap / FAR) + LEAP * gap
                    elif dt < SWEEP and 0 <= gap <= 1: again = 0.6   # one sweep of the hand over the keys
                    else:
                        d = 1 if a + b > pa + pb else -1
                        roll = ROLL * hurry(dt, most=5.0) * min(2.0, max(1.0, abs(a + b - pa - pb) / 4))   # wide keys are far for the next finger
                        before = hits[-2] if len(hits) > 1 and s - hits[-2][0] < 0.35 else None
                        if before is None or abs(sum(before[1]) - pa - pb) < 1: again = roll
                        else:
                            q, r = before[1]
                            if (pa + pb - q - r) * d > 0: again = roll * (0.85 if flick or max(b, r) - min(a, q) <= SPAN else 1.2)   # on in the same direction, further than the fingers reach: a hand each
                            else: again = TRILL * hurry(dt, most=8.0) + (0.5 * hurry(s - before[0]) if min(b, r) - max(a, q) > 0 else 0)
                    if flick and gap <= STEP: again *= 0.5   # rubbed
                cost += again * rough
        if left and not going and not (holds and (now[1 - side] or other_holds)) and not (hits and hits[-1][0] >= left[0]): cost += off(leap(a, b, *left[1]), s - left[0])
        if s - up < RISE and going not in ('swipe', 'drag'): cost += LIFTED * hurry(s - up, RISE, 7.0)
        if line > s + 0.05 and other_line <= s + 0.05: cost += AWAY   # it keeps an AIR line up
        # and the other hand
        side_by = (lambda k, o: jam(k, o)) if (side == 0) != swapped else (lambda k, o: jam(o, k))
        if side == 0 and now[1]: cost += 1.5 * max(side_by(k, (st[0], st[1])) for k in keys for st in now[1]) * (CROSSING if post or rounds else 1.0)
        def over(o):   # across a hand at o: getting there costs, not each key struck there
            c = max(side_by(k, o) for k in keys) * (CROSSING if rounds else ALONG if going else 1.0)
            return STAY * c if c >= 2.75 and not going and hits and s - hits[-1][0] < AGAIN and side_by(hits[-1][1], o) >= 2.75 else c
        gone = 0.0   # what the place where it let go of a long note counts for: it may be on its way already
        if other_holds:
            for i in other_holds:
                o = self.keys(i, t)
                if self.longs[i].last > t: cost += over(o)
                elif not now[1 - side]: gone = max(gone, over(o))
        elif other_left and s - other_left[0] < 0.25: gone = (1 - (s - other_left[0]) / 0.25) * over(other_left[1])
        cost += GONE * gone
        if others and s - others[-1][0] < (0.15 if other_holds else PRESENT):
            last = others[-1]
            fade = 0.0 if other_holds else 1 - (s - last[0]) / PRESENT
            if not other_left or other_left[0] < last[0]: cost += max(0.3 * fade, 1 - (s - last[0]) / 0.15) * max(side_by(k, last[1]) for k in keys) * (CROSSING if rounds else 1.0)
            # The keys the other hand struck last, or the run it is in: it goes on with them.
            if min(b, last[1][1]) - max(a, last[1][0]) > 0 and not (hits and hits[-1][0] > last[0] - PRESENT and min(b, hits[-1][1][1]) - max(a, hits[-1][1][0]) > 0): cost += 0.4 * fade
            if len(others) > 1 and cost and s - last[0] < 0.09 and last[0] - others[-2][0] < 0.09:
                d = last[1][0] - others[-2][1][0]
                if d and (a - last[1][0]) * d > 0 and max(a - last[1][1], last[1][0] - b) <= STEP and max(last[1][0] - others[-2][1][1], others[-2][1][0] - last[1][1]) <= STEP: cost += 0.3
        # What the other hand did since this one struck last, now that it is known where this
        # one went meanwhile: hands that run on side by side do not cross, though each strikes
        # beyond where the other one was.
        if hits and others and s - hits[-1][0] < 2 * PRESENT:
            t0, (p, q) = (left if left and left[0] >= hits[-1][0] else hits[-1])[:2]
            for u, o, *_ in others:
                if t0 < u < s:
                    f = (u - t0) / (s - t0)
                    cost += side_by((p + (a - p) * f, q + (b - q) * f), o) * (CROSSING if rounds else 1.0)
        return cost


def hands_of(chart, beam=BEAM, motion=None):
    """(path, broken, tight): the most natural way of hands.play() that breaks no limit a way without
    Comfort keeps. The nicest ways may leave the beam none that gets through a hard place later: then
    one that forgets comfort just before what broke, and well before it, at last the way without."""
    def way(beam, **ease):
        path = []
        return path, *play(chart, beam, path=path, **ease)
    def again(best, beam, before, saved=None):
        return way(beam, comfort=Comfort(chart, [(t - before, t + BEAT) for t, _ in best[1]], motion, saved))
    motion = motion or motions(chart)
    comfort = Comfort(chart, motion=motion)
    best = way(beam, comfort=comfort)
    if best[1]: best = min(best, again(best, beam, 2 * BEAT, comfort.saved), key=lambda way: len(way[1]))
    if not best[1]: return best
    plain = way(PLAIN)
    def worse(way):   # places it breaks where the plain way does not, and how many more
        return sum(all(abs(t - u) > RES for u, _ in plain[1]) for t, _ in way[1]) + max(0, len(way[1]) - len(plain[1]))
    if worse(best): best = min(best, again(best, 2 * beam, 2 * RES), plain, key=worse)
    return best


# ---- fingers ----

# Where the fingertips of a relaxed right hand lie, in keys from the index finger, and how far
# each gives to either side. A key is some 2.5 cm: neighbouring fingers are a key or so apart,
# two and a half at a stretch; the thumb swings furthest. From thumb to little finger that
# is 6 keys at rest and 8 spread, which is hands.HAND: under 9 keys between what a hand touches.
TIP = {THUMB: -2.5, INDEX: 0.0, MIDDLE: 1.2, RING: 2.4, LITTLE: 3.4}
GIVE = {THUMB: 1.5, INDEX: 0.6, MIDDLE: 0.4, RING: 0.4, LITTLE: 0.7}
STRIKES = {THUMB: 0.8, INDEX: 0.0, MIDDLE: 0.05, RING: 0.4, LITTLE: 0.8}     # how badly a finger strikes
INSIDE = {THUMB: 0.0, INDEX: 0.5, MIDDLE: 0.8, RING: 1.0, LITTLE: 1.4}       # the same on the thumb's side of the one long note it holds: that is the thumb's
HOLDS = {THUMB: 0.4, INDEX: 0.25, MIDDLE: 0.25, RING: 0.35, LITTLE: 0.35}     # and holds
REACH = 0.15         # it holds with the finger furthest from where it strikes: so much each finger beyond that one
BEND = 0.12          # a key that the fingers lie closer together or further apart than at rest
PASS = 1.0           # to pass a long note on to another finger of the same hand
PRESSED = 3.0        # to press a long note with the finger that holds the stack it comes onto
ELSE = 0.8           # another finger on the way of a motion
STILL = 4.0          # and that while the hand strikes nothing: there is no reason to
SPREAD = ((4, 2), (7, 3))   # a key this wide is struck with so many fingers, if they have nothing else to do
OTHER = 1.5          # another finger on the key one has just struck
OVER = 1.0           # the hand passes that finger over the next one to do so
QUIET = 0.15         # seconds
DRAG = 0.05          # seconds: notes side by side faster than this are swept over with one finger (米粒大划)
BESIDE = {INDEX: (MIDDLE, RING), MIDDLE: (INDEX, RING), RING: (MIDDLE, INDEX)}   # which join it, in this order
SHIFT = 0.12         # a key the hand moves for its fingers to lie so
LEAPS = 4.0          # keys: further than this the arm goes, for a quarter of that a key
KEEP = 10            # ways kept at each time


def together(items, joined):
    """The items one finger serves as one: notes struck on top of each other, a head with an ExTAP on it, a
    wide long note round another. [(a, b, id, what, flick)] -> [(a, b, ids, what, flick)], the keys they share.
    joined: {long note: which of these it was in}. One that is held stays with the finger it has: it presses
    nothing else, and long notes pressed together are one until they part. A stack of long notes in one place is
    one too: a new one on it is pressed with the next finger, which holds them all from then on."""
    rank = ('press', 'take', 'strike', 'hold')
    out, taken = [], set()   # taken: those that one it holds has joined already: the others stay where they are
    for a, b, i, what, flick in sorted(items, key=lambda x: (rank.index(x[3]), x[1] - x[0], x[0])):
        for k, (p, q, ids, main, f) in enumerate(out):
            if min(b, q) - max(a, p) < 1: continue
            if what == 'hold': one = main == 'press' and abs(a - p) <= 1 and abs(b - q) <= 1 or main == 'hold' and joined.get(i) == joined.get(ids[0]) or main == 'take' and k not in taken and a <= p and q <= b
            else: one = main in ('press', 'strike') if what == 'strike' else main != 'strike' and a <= p and q <= b
            if one and what == 'hold' and main == 'take': taken.add(k)
            if one: out[k] = (max(a, p), min(b, q), ids + (i,), main, f and flick); break
        else: out.append((a, b, (i,), what, flick))
    joined.clear()
    joined.update((i, k) for k, x in enumerate(out) for i in x[2] if i < 0)
    return out


def orders(items, held=()):
    """The items (a, b, ...) from thumb to little finger: as they lie; one that is struck on top of
    a long note, with room for both, goes to either side of the finger that holds it. held: {long note: finger},
    long notes less than a key apart may lie any way round, so as they are held."""
    items = sorted(items, key=lambda x: (x[0] + x[1], x[0]))
    yield items
    if held and all(x[2][0] in held for x in items):
        kept = sorted(items, key=lambda x: held[x[2][0]])
        if kept != items and all(p[0] + p[1] <= q[0] + q[1] + 2 for i, p in enumerate(kept) for q in kept[i + 1:]): yield kept
    for k in range(len(items) - 1):
        p, q = items[k], items[k + 1]
        if min(p[1], q[1]) - max(p[0], q[0]) >= 2: yield items[:k] + [q, p] + items[k + 2:]


def fingering(events):
    """events of one hand, as a right hand (thumb left): (seconds, [(a, b, id, what, flick)]), id: under 0 a long note, what:
    'strike', 'press' (a long note struck), 'take' (one the other hand passes on) or 'hold' (one it
    has already), flick: 1 a FLK, 2 a key the hand rubs or drags over in one motion with the last.
    Returns [{id: finger}], one for each event."""
    start = (0.0, 12.0, -9.0, (None,) * 5, (), None, None)   # cost, the index finger is at, when, last use of each finger, {long: finger}, last way, fingers
    states, was, joined = [start], {}, {}
    for s, items in events:
        found = {}
        # A slide it holds carries the hand along: that is no reason to change fingers.
        moves = [(a - was[i][0], b - was[i][1]) for a, b, i, what, _ in items if what == 'hold' and i in was]
        carried = sum(min(m, key=abs) for m in moves if m[0] * m[1] > 0) / max(1, len(moves))
        was = {i: (a, b) for a, b, i, what, _ in items if i < 0}
        items = together(items, joined)
        while len(items) > 5:   # more keys than fingers: the nearest two together
            items.sort()
            k = min(range(len(items) - 1), key=lambda k: items[k + 1][1] - items[k][0])
            p, q = items[k], items[k + 1]
            items[k:k + 2] = [(p[0], q[1], p[2] + q[2], p[3] if p[3] != 'strike' else q[3], p[4] and q[4])]
        inner = [2 * a for a, _, _, what, _ in items if what != 'strike']
        inner = inner[0] if len(inner) == 1 else -99.0   # (twice where it begins, as a + b is twice a key's middle)
        ways = []   # (the keys from the thumb out, their fingers, what it costs in any case, where the index finger can be, and after it: what they hold, last strikes, fingers used)
        still = all(what == 'hold' for _, _, _, what, _ in items)
        for order in orders(items, dict(states[0][4]) if len(items) > 1 else ()):
            for fs in itertools.combinations(range(1, 6), len(items)):
                add, lo, hi, near, far = 0.0, -99.0, 99.0, -99.0, 99.0
                on = {f for (_, _, _, what, _), f in zip(order, fs) if what != 'strike'}
                for (a, b, ids, what, flick), f in zip(order, fs):
                    lo = max(lo, a + 0.5 - TIP[f] - GIVE[f]); hi = min(hi, b - 0.5 - TIP[f] + GIVE[f])
                    m = min(1.0, (b - a) / 2)
                    near = max(near, a + m - TIP[f]); far = min(far, b - m - TIP[f])
                    if what == 'hold': continue
                    if what != 'strike': add += HOLDS[f]
                    else: add += REACH * sum(5 - h if f < h else h - 1 for h in on)
                    if what == 'strike': add += INSIDE[f] if a + b < inner else STRIKES[f]
                if near > far: add += BEND * (near - far)
                if lo > hi: add += 0.4 * (lo - hi) + 2 * max(0, lo - hi - 2); lo = hi = (lo + hi) / 2
                hold = tuple(sorted((i, f) for (_, _, ids, what, _), f in zip(order, fs) if what != 'strike' for i in ids if i < 0))
                struck = [(f - 1, (s, a, b, flick)) for (a, b, _, what, flick), f in zip(order, fs) if what in ('strike', 'press')]
                ways.append((order, fs, add, lo, hi, hold, struck, tuple(f for (_, _, _, what, _), f in zip(order, fs) if what != 'hold')))
        for state in states:
            cost, x, when, uses, held, _, _ = state
            x += carried
            has = dict(held)
            dt = max(s - when, 0.01)
            last = max((u[0] for u in uses if u), default=-9.0)
            fresh = [(g, u) for g, u in enumerate(uses, 1) if u and s - u[0] < 0.4 and g not in has.values()]   # what it struck just before, but for the fingers that hold
            for order, fs, add, lo, hi, hold, struck, new in ways:
                slow = SHIFT
                for (a, b, ids, what, flick), f in zip(order, fs):
                    if held and what != 'strike':
                        by = {has[i] for i in ids if i in has}
                        if what == 'press': add += PRESSED if f in by else 0.0
                        elif by and f not in by: add += STILL if still else PASS
                    if what == 'hold' or what == 'take': continue
                    use = uses[f - 1]
                    if flick == 2:   # the finger stays as it is, the hand goes
                        add, slow = add + (0.0 if use and use[0] == last else ELSE), 0.02
                        continue
                    if use:
                        again = hurry(s - use[0]) * (0.6 if min(b, use[2]) > max(a, use[1]) else 1.0)
                        if s - use[0] < DRAG and use[0] == last and 0 <= max(a - use[2], use[1] - b) <= 1: again, slow = 0.1, 0.02   # dragged on over the keys
                        add += again * 0.3 if flick and use[3] else again
                    for g, u in fresh:
                        if g == f: continue
                        if same(a, b, u[1], u[2]): add += OTHER if u[0] == last else OTHER + 0.5 * hurry(s - u[0])   # (a trill is two fingers', not four's in turn)
                        elif u[0] == last and s - last < QUIET and (a + b - u[1] - u[2]) * (f - g) < 0: add += OVER
                to = min(max(x, lo), hi)
                d = abs(to - x)
                add += slow * min(d, 0.75 * LEAPS + 0.25 * d) * min(5.0, (AGAIN / dt) ** 2)
                key = hold, round(to), new
                old = found.get(key)
                if old is None or cost + add < old[0]:
                    now = list(uses)
                    for f, use in struck: now[f] = use
                    found[key] = (cost + add, to, s, tuple(now), hold, state, {i: f for it, f in zip(order, fs) for i in it[2]})
        states = sorted(found.values(), key=lambda x: x[0])[:KEEP]
    best, out = states[0], []
    while best[5] is not None: out.append(best[6]); best = best[5]
    return out[::-1]


def widen(events, chosen):
    """The fingers that come down beside the chosen one on a wide key, where the hand strikes nothing else
    and they strike no other key just before or after: a tuple for each event."""
    out = []
    for k, ((s, items), got) in enumerate(zip(events, chosen)):
        out.append(())
        mine = [x for x in items if x[3] != 'hold']
        if len(mine) != 1 or mine[0][3] != 'strike' or not got: continue
        a, b, i = mine[0][:3]
        many = max([n for w, n in SPREAD if b - a >= w], default=1)
        busy = {got[x[2]] for x in items if x[3] == 'hold'}
        if busy: busy |= {f for f in range(1, 6) if any((f - h) * (got[i] - h) < 0 for h in busy)}   # (not over a finger that holds)
        for j in (k - 1, k + 1):
            if 0 <= j < len(events) and abs(events[j][0] - s) < QUIET:
                busy |= {chosen[j].get(x[2]) for x in events[j][1] if min(x[1], b) - max(x[0], a) <= 0 or x[3] != 'strike'}
        more = BESIDE.get(got[i], ())
        free = next((n for n, f in enumerate(more) if f in busy), len(more))
        out[-1] = more[:min(free, many - 1)]
    return out


# ---- both together ----

def where(track, s):
    """The keys a hand is at at s, on the way between what it struck and let go of (s, a, b); None when that is
    long ago. So the hands of an alternation that runs on over the middle do not cross: that is a roll (楼梯)."""
    k = bisect.bisect_left(track, (s,))
    before = track[k - 1] if k and s - track[k - 1][0] < PRESENT else None
    after = track[k] if k < len(track) and track[k][0] - s < PRESENT else None
    if before and after:
        f = (s - before[0]) / max(after[0] - before[0], 1e-6)
        return before[1] + (after[1] - before[1]) * f, before[2] + (after[2] - before[2]) * f
    near = before or after
    return near and near[1:]


def beyond(side, keys, other):
    """Whether a hand is across the other one: its keys lie on the far side of the other hand's, but for a
    third; or in the far quarter of the field, further out than the other hand."""
    (a, b), (c, d) = (keys, other) if side == 0 else (other, keys)   # left, right
    past = (a + b - c - d) / 2
    return past >= 2 and d - a <= max(1, min(b - a, d - c) / 3) or past >= 1 and other[1] - other[0] < WIDE and (a + b >= 24 if side == 0 else c + d <= 8)


def across(touches, seconds):
    """Marks what is struck across the other hand, and the wide keys either hand may strike."""
    tracks = ([], [])   # by hand: where it is known to be
    for x in touches:
        if x.kind == 'AIR' or x.width > 12: continue   # (one over the whole field does not say where the hand is)
        tracks[x.hand].append((seconds(x.tick), x.cell, x.cell + x.width))
        if x.held:
            c, w = x.source.at(x.end)
            tracks[x.held[-1][1]].append((seconds(x.end), c, c + w))
    for k in tracks: k.sort()
    holding = sorted(((a[0], end, a[1], x) for x in touches if x.held for a, end in zip(x.held, [b[0] for b in x.held[1:]] + [x.end])), key=lambda h: h[0])
    now = {}
    for x in touches: now.setdefault(x.tick, []).append(x)
    going, k = [], 0
    for t in sorted(now):
        while k < len(holding) and holding[k][0] < t: going.append(holding[k]); k += 1
        going = [h for h in going if h[1] > t]
        for x in now[t]:
            if x.kind == 'AIR': continue
            other = [(y.cell, y.cell + y.width) for y in now[t] if y.hand != x.hand and y.kind != 'AIR']
            for _, _, hand, y in going:
                if hand != x.hand:
                    c, w = y.source.at(t)
                    other.append((c, c + w))
            x.both = x.width >= WIDE and not other
            if x.both or x.width > 12: continue   # (whichever hand it was)
            keys = (x.cell, x.cell + x.width)
            if not other: other = [k for k in [where(tracks[1 - x.hand], seconds(t))] if k]
            # (the other hand long gone: over at its end of the field)
            x.crossed = any(beyond(x.hand, keys, o) for o in other) if other else keys[0] >= 11 if x.hand == 0 else keys[1] <= 5


def swept(l, t, seconds):
    """(a, b): the keys any of which hold long note l at t (hands.SLIDE_AREA): under one that shakes the finger lies still."""
    c, w = l.at(t)
    if l.kind != 'SLD': return c, c + w
    k = max(1, round(24 * SLIDE_AREA / max(seconds(t + 24) - seconds(t), 1e-6)))
    a, b = max(l.tick, t - k), min(l.last, t + k)
    at = [(c, w), l.at(a), l.at(b)] + [p[1:3] for p in l.points if a < p[0] < b]
    return min(c for c, w in at), max(c + w for c, w in at)


def perform(chart):
    """How a good player would play the chart (Performance)."""
    motion = links, *_ = motions(chart)
    path, broken, tight = hands_of(chart, motion=motion)
    known = {}
    seconds = lambda t: known[t] if t in known else known.setdefault(t, chart.seconds(t))
    notes, starts, ends, rising = {}, {}, {}, {}
    for n in chart.notes:
        if n.kind != 'AIR': notes.setdefault(n.tick, []).append(n)
    for i, l in enumerate(chart.longs):
        if l.kind != 'GUIDE': starts.setdefault(l.tick, []).append(i); ends.setdefault(l.last, []).append(i)
    for l in chart.lines: rising.setdefault(l.points[0][0], []).append((*l.points[0][1:3], seconds(l.points[-1][0])))
    separate = staggered_releases(chart)
    keeps, aloft = [-9.0, -9.0], [False, False]   # by hand: until when it is up on an AIR line
    touches, lifts, longs = [], [], {}
    struck = {}   # (seconds, a, b): the hand
    events = ([], [])   # by hand: (tick, what fingering() asks for), a long note's id is ~its index
    for t, way, hands, _ in path:
        first, way, new = len(touches), iter(way), ([], [])   # in the order of hands.requirements(): notes, then long notes
        for n in notes.get(t, []):
            side = next(way)
            key = n.cell, n.cell + n.width
            link = links.get((t, *key), ('trill',))
            on = link[0] in ('rub', 'taps', 'drag', 'swipe') and struck.get(link[1:]) == side   # it goes on rubbing or dragging
            struck[seconds(t), key] = side
            new[side].append((*key, len(touches), 'strike', 2 if on else int(n.kind == 'FLK')))
            touches.append(Touch(t, t, n.cell, n.width, n.kind, side, (), n.air, source=n))
        for i in starts.get(t, []):
            l, side = chart.longs[i], next(way)
            c, w = l.points[0][1:3]
            new[side].append((c, c + w, ~i, 'press', False))
            longs[i] = Touch(t, l.last, c, w, l.kind, side, (), l.air, held=[(t, side, ())], source=l)
            touches.append(longs[i])
        for side in (0, 1):
            for i in hands[side].holds:
                if longs[i].tick == t: continue
                a, b = swept(chart.longs[i], t, seconds)
                took = longs[i].held[-1][1] != side
                if took: longs[i].held.append((t, side, ()))
                new[side].append((a, b, ~i, 'take' if took else 'hold', False))
            if len(new[side]) > 1 or any(x[3] != 'hold' for x in new[side]): events[side].append((t, new[side]))   # (two it holds may part)
        # Who goes up: the hand of an AIR, of a long note's end flicked up, or below the start of an AIR
        # line; the other one if it is up on a line already, or this one holds a long note on.
        below = [(x.cell, x.cell + x.width, x.hand, x.air) for x in touches[first:] if not x.held]
        below += [(c, c + w, longs[i].held[-1][1], longs[i].air) for i in ends.get(t, []) for c, w in [chart.longs[i].at(t)]]
        rise, releases = {}, set()
        for a, b, side, up in below:
            ends_at = [until for c, w, until in rising.get(t, []) if a < c + w and c < b]
            if up in UP or ends_at: rise[side] = max([rise.get(side, -9.0), *ends_at])
            if (t, a, b) in separate: releases.add(side)
        s = seconds(t)
        for side in (0, 1):
            down = any(x[3] in ('strike', 'press') for x in new[side])
            if down and keeps[side] <= s: keeps[side] = -9.0
            aloft[side] = not down and keeps[side] > s - ALOFT
        for side in sorted(rise):
            occupied = hands[side].holds and hands[side].air <= s
            who = 1 - side if occupied or aloft[1 - side] and side not in releases else side
            keeps[who] = max(keeps[who], rise[side])
            if (t, who) not in lifts[-2:]: lifts.append((t, who))
    for side in (0, 1):
        turn = lambda a, b: (a, b) if side else (16 - b, 16 - a)
        timed = [(seconds(t), [(*turn(a, b), *x) for a, b, *x in items]) for t, items in events[side]]
        chosen = fingering(timed)
        for (t, items), got, more in zip(events[side], chosen, widen(timed, chosen)):
            for _, _, i, what, _ in items:
                f = (got[i],)
                if what == 'strike': touches[i].fingers = f + more; continue
                x = longs[~i]
                if what == 'press': x.fingers = f
                k = max(k for k, h in enumerate(x.held) if h[0] <= t)
                if x.held[k][0] == t: x.held[k] = (t, side, f)
                elif x.held[k][2] != f: x.held.insert(k + 1, (t, side, f))
    up = {}
    for t, side in lifts: up[t] = side
    for n in chart.notes:   # (an AIR on nothing)
        if n.kind == 'AIR': touches.append(Touch(n.tick, n.tick, n.cell, n.width, 'AIR', up.get(n.tick, int(n.cell + n.width / 2 >= 8)), (), n.air, source=n))
    touches.sort(key=lambda x: (x.tick, x.cell))
    across(touches, seconds)
    return Performance(touches, lifts, broken, tight)


def runs(chart, perf, gap=0.15):
    """(longest run of one hand alone with its strikes under `gap` apart, [(first tick, last tick, hand, strikes)]
    of the one-hand trills: four or more back and forth between two places)."""
    times = {}
    for x in perf.touches:
        if x.kind != 'AIR': times.setdefault(x.tick, [[], []])[x.hand].append((x.cell, x.cell + x.width))
    longest, run, trills = (0, 0, 0), None, []   # (strikes, tick, hand)
    last = [[], []]   # by hand: (seconds, a, b, tick)
    going = [None, None]
    for t in sorted(times):
        s = chart.seconds(t)
        alone = [side for side in (0, 1) if times[t][side] and not times[t][1 - side]]
        if alone and run and run[2] == alone[0] and s - run[3] < gap: run = (run[0] + 1, run[1], run[2], s)
        else: run = (1, t, alone[0], s) if alone else None
        if run and run[0] > longest[0]: longest = run[:3]
        for side in (0, 1):
            if not times[t][side]: continue
            now = (s, min(k[0] for k in times[t][side]), max(k[1] for k in times[t][side]), t)
            L = last[side] = last[side][-2:] + [now]
            on = lambda p, q: min(p[2], q[2]) > max(p[1], q[1])
            back = len(L) == 3 and s - L[1][0] < gap and L[1][0] - L[0][0] < gap and on(L[0], now) and not on(L[1], now) and not on(L[0], L[1])
            g = going[side]
            if back and g: g[1], g[3] = t, g[3] + 1
            elif back: going[side] = [L[0][3], t, side, 3]
            else:
                if g and g[3] >= 4: trills.append(tuple(g))
                going[side] = None
    trills += [tuple(g) for g in going if g and g[3] >= 4]
    return longest, sorted(trills)


def stats(chart, perf):
    """{name: number} of a chart: what --stats prints."""
    struck = [x for x in perf.touches if x.kind != 'AIR']
    n = max(1, len(struck))
    longest, trills = runs(chart, perf)
    return {'notes': len(struck), 'left': sum(x.hand == 0 for x in struck) / n, 'crossed': sum(x.crossed for x in struck) / n,
        'run': longest[0], 'run at': longest[1], 'run hand': longest[2], 'trills': len(trills), 'trill notes': sum(x[3] for x in trills) / n,
        'longest trill': max(trills, key=lambda x: x[3], default=None), 'passed on': sum(a[1] != b[1] for x in struck for a, b in zip(x.held, x.held[1:]))}


def lines(chart, perf, start=0.0, stop=1e9):
    """One line a time: who strikes what with which fingers, and what is held on from before."""
    name = lambda hand, fingers: 'LR'[hand] + ''.join(NAMES[f] for f in fingers)
    keys = lambda a, w: f'{round(a)}-{round(a + w)}'
    now, held = {}, [x for x in perf.touches if x.held]
    for x in perf.touches: now.setdefault(x.tick, []).append(x)
    for t in {h[0] for x in held for h in x.held}: now.setdefault(t, [])
    for t in sorted(now):
        if not start * RES <= t < stop * RES: continue
        out = [f"{name(x.hand, x.fingers)} {keys(x.cell, x.width)}{'' if x.kind == 'TAP' else ' ' + x.kind}{x.air and ' ' + x.air}{'=' if x.held else ''}{'*' if x.crossed else ''}{'|' if x.both else ''}" for x in now[t]]
        on = []
        for x in held:
            if x.tick < t < x.end:
                a, b = [h for h in x.held if h[0] <= t][-1], [h for h in x.held if h[0] < t][-1]
                on.append((name(*b[1:]) + '→' if a != b else '') + name(*a[1:]) + ' ' + keys(*x.source.at(t)))
        up = ''.join('LR'[side] for u, side in perf.lifts if u == t)
        yield f'{t / RES:9.3f}  ' + '  '.join(out) + (f"  up {up}" if up else '') + ('  || ' + '  '.join(on) if on else '')


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0], epilog=' '.join(f'{v} {n}' for v, n in zip(NAMES.values(), ('thumb,', 'index,', 'middle,', 'ring,', 'little finger;')))
        + ' * hands crossed, = held on, | either hand or both')
    ap.add_argument('charts', nargs='+')
    ap.add_argument('--from', dest='start', type=float, default=0.0, metavar='M'); ap.add_argument('--to', type=float, default=1e9, metavar='M')
    ap.add_argument('--stats', action='store_true', help='numbers of the whole chart only')
    a = ap.parse_args()
    for path in a.charts:
        chart = load_c2s(path)
        perf = perform(chart)
        if not a.stats:
            if len(a.charts) > 1: print(path)
            print('\n'.join(lines(chart, perf, a.start, a.to)))
            continue
        m = stats(chart, perf)
        trill = m['longest trill']
        print(f"{path}: {m['notes']} notes, L {m['left']:.0%} R {1 - m['left']:.0%}, longest fast run of one hand {m['run']} ({'LR'[m['run hand']]} at {m['run at'] / RES:.3f}), "
              f"crossed {m['crossed']:.1%}, one-hand trills {m['trills']}" + (f" ({m['trill notes']:.1%} of the notes, longest {trill[3]}: {'LR'[trill[2]]} at {trill[0] / RES:.3f})" if trill else '')
              + f", long notes passed on {m['passed on']}, {len(perf.broken)} not playable")


if __name__ == '__main__':
    main()
