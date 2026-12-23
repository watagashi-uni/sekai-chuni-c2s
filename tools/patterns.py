"""Says where in a c2s each playing technique is, how much of it there is and how hard it is.

  patterns.py chart.c2s ...            what the chart asks for most, and where; a line a technique
  patterns.py --all chart.c2s          every passage in order of time
  patterns.py --kind 交互 chart.c2s    one technique only (its name here or in the code; may be repeated)

A passage is a stretch of one technique: from which measure to which, by which hands, how
many notes, and its strength, how hard one of its notes is: 1 is what such notes are like
in most official charts of level 12 and up. dimensions() makes one number a technique of
them: what each second holds, the fullest seconds counting most (HARDEST; 体力 LASTING), so that it grows
with how much there is and with how hard it is, but not without end in a long chart. The
points of a passage are its part of that number: why the chart scores as it does.

Hands come from fingers.perform(): a way a good player could play it, not the only one. So
the rules go by spacing and place, and ask for a hand only where that was found to tell the
technique better or is what it means (叠, 纵连, 交互, 单手交互, 锁手, 出张, 体力, 大移动).
Times are in seconds, places in keys. RELIABLE says how far each dimension can be trusted;
worth_naming() leaves the passages worth a name on a picture.
"""
import argparse
import bisect
import itertools
import math
from dataclasses import dataclass
from c2s import RES, load_c2s

UP, DOWN = ('AIR', 'AUL', 'AUR'), ('ADW', 'ADL', 'ADR')
TAPS = ('TAP', 'CHR', 'HLD', 'SLD')   # what a finger strikes; FLK is rubbed
KINDS = {'4k': '4K', 'Keyboard': '键盘', 'Jacks': '叠', 'Xhanding': '出张', 'Trill': '交互', 'Rolls': '楼梯', 'Stamina': '体力', 'USAO': '布', 'Cyaegha': 'Cyaegha配置',
    'Small Notes': '米粒', 'Tap Slides': '米粒大划', 'Anchor Hold': '锁手', 'Split Trill': '单手交互', 'Tateren': '纵连', 'Train': '搓', 'Gimmick': '特效',
    'speed': '手速', 'chords': '多押', 'AIR': '抬手', 'rhythm': '变拍', 'move': '大移动', 'holds': '长条'}
HINTS = ('Gimmick',)   # something to read, not to do: no dimension
# What one note of each is worth by the rules below, the middle one of official charts >= 12 (weighted by notes): strength 1.
ORDINARY = {'4k': 0.597, 'Keyboard': 0.248, 'Jacks': 0.408, 'Xhanding': 1.73, 'Trill': 1.27, 'Rolls': 0.32, 'Stamina': 0.376, 'USAO': 0.636, 'Cyaegha': 0.754,
    'Small Notes': 1.93, 'Tap Slides': 1.12, 'Anchor Hold': 0.75, 'Split Trill': 0.691, 'Tateren': 0.82, 'Train': 1.1, 'Gimmick': 1.38, 'speed': 1.84,
    'chords': 2.09, 'AIR': 0.51, 'rhythm': 0.8, 'move': 0.756, 'holds': 1.17}
# How far each dimension can be trusted: 2A - 1, where A is how often, of two official charts within 0.2 of each other's constant,
# the one players name the technique for has more of it (0.5 is chance): by their tags, remarks, practice lists and a skill
# questline, each weighted by the charts it names, on the half of the open charts no rule was tuned on. Under 0.2: no dimension.
RELIABLE = {'4k': 0.61, 'Keyboard': 0.62, 'Jacks': 0.62, 'Xhanding': 0.49, 'Trill': 0.75, 'Rolls': 0.63, 'Stamina': 0.68, 'USAO': 0.89, 'Cyaegha': 0.85,
    'Small Notes': 0.65, 'Tap Slides': 0.75, 'Anchor Hold': 0.59, 'Split Trill': 0.75, 'Tateren': 0.72, 'Train': 0.76,
    'speed': 0.32, 'chords': 0.54, 'AIR': 0.36, 'rhythm': 0.46, 'move': 0.24, 'holds': 0.47}
HARDEST = 0.98       # each second counts this much of the next fuller one: about the fullest 50 seconds
LASTING = {'Stamina': 0.9825}  # but of these so much: about the fullest 57, what tires is a song that does not let go
TIRED, RESTED = 8.0, 4.0    # seconds over which an arm tires and rests; efforts a second it can go on with for long
WEARY = 1.5          # what goes beyond that tires by this power of it
SHAKE = 0.25         # seconds there and back: a hand rests on a SLIDE that swings by less than six keys in that time
SWAPPED = 0.2        # a strike with the hands crossed, where each holds what the other could: they may as well hold it the other way round
PINNED = 2.0         # and one across a hand that holds two long notes: it cannot make room (TECHNOPOLIS 2085)
COLUMN = 3           # rows a 纵连 takes at least
ALONE = 0.25         # seconds at most from an AIR on one side to the chord the other hand strikes alone, and from there to the next row
JOIN, LONG = 0.6, 10.0   # seconds: passages of one kind nearer than this are one, up to so long together: a long one says little about where


@dataclass
class Passage:
    kind: str            # one of KINDS
    start: int           # ticks
    end: int
    hands: tuple         # (0,) left, (1,) right or (0, 1)
    count: int           # notes; of AIR the times a hand goes up, of 体力 what an arm does
    strength: float      # how hard one of them is, 1: ordinary
    spread: tuple = ()   # ((second, how much of it falls in that one), ...) where that is not even


class Hit:
    """A note struck, or the head of a long one, on the keys a-b."""
    __slots__ = ('t', 's', 'a', 'b', 'w', 'm', 'kind', 'hand', 'x', 'up', 'down')

    def __init__(self, x, s, up):
        self.t, self.s, self.a, self.b, self.w, self.m = x.tick, s, x.cell, x.cell + x.width, x.width, x.cell + x.width / 2
        self.kind, self.hand, self.x = x.kind, x.hand, x
        air = '' if x.held else x.air   # (the AIR of a long note is on its end)
        self.up, self.down = air in UP or up, air in DOWN


class View:
    """The chart as the rules read it: hits by time, what is held over them, when a hand goes up, what is only rubbed."""

    def __init__(self, chart, perf):
        self.chart, self.perf = chart, perf
        self.known, self.ticks, self.acc = {}, [t for t, _ in chart.bpms], [0.0]
        for (t, b), (u, _) in zip(chart.bpms, chart.bpms[1:]): self.acc.append(self.acc[-1] + (u - t) * 240 / RES / b)
        rising = {}   # an AIR line that starts on a note lifts the hand as an AIR does
        for l in chart.lines: rising.setdefault(l.points[0][0], []).append(l.points[0][1:3])
        self.hits = [Hit(x, self.sec(x.tick), any(c < x.cell + x.width and x.cell < c + w for c, w in rising.get(x.tick, ()))) for x in perf.touches if x.kind != 'AIR']
        self.rows = []
        for h in self.hits:
            if self.rows and self.rows[-1][0].t == h.t: self.rows[-1].append(h)
            else: self.rows.append([h])
        self.times = [r[0].t for r in self.rows]
        self.longs = [x for x in perf.touches if x.held]
        self.on, k, going = [], 0, []   # by row: (a, b, hand, touch) of the long notes that began before and end after it
        for t in self.times:
            while k < len(self.longs) and self.longs[k].tick < t: going.append(self.longs[k]); k += 1
            going = [x for x in going if x.end > t]
            self.on.append([(c, c + w, [h[1] for h in x.held if h[0] <= t][-1], x) for x in going for c, w in [x.source.at(t)]])
        self.lifts = sorted((t, side, self.sec(t)) for t, side in perf.lifts)
        self.rub()

    def sec(self, t):
        if t not in self.known:
            i = max(0, bisect.bisect_right(self.ticks, t) - 1)
            self.known[t] = self.acc[i] + (t - self.ticks[i]) * 240 / RES / self.chart.bpms[i][1]
        return self.known[t]

    def rub(self):
        """Finds what a hand drags along (slides: 米粒大划) or rubs in place (rubs: 搓) instead of striking it note by note."""
        flicks, taps = [h for h in self.hits if h.kind == 'FLK'], [h for h in self.hits if h.kind in TAPS]
        self.slides = [c for c in chains(flicks, climbs, 0.13, 3) if far(c) >= 5]
        self.slides += [c for c in chains(taps, climbs, 0.075, 3) if far(c) >= 4 and pace(c) <= (0.032 if len(c) == 3 else 0.06 if wide(c) <= 2.5 else 0.0425)]
        here = lambda by: lambda c, x: over(c[-1], x) >= 0.6 * min(c[-1].w, x.w) and even(c, x, by)
        stays = lambda c: far(c) < 6 or far(c) < 0.7 * sum(abs(q.m - p.m) for p, q in zip(c, c[1:]))
        self.rubs = [c for c in chains(flicks, here(1.6), 0.16, 3) + chains(taps, here(1.35), 0.0675, 4)
            if stays(c) and (len(c) > 4 or c[0].kind != 'FLK' or pace(c) <= 0.1)]
        self.rubbed = {id(h) for c in self.slides + self.rubs for h in c}
        self.taps = [h for h in taps if id(h) not in self.rubbed]   # what is struck

    def chorded(self, c):
        """Whether the run c is only read into chords: at a third of its steps or more both rows have both of its places."""
        def there(h, t): return any(y is not h and 2 * over(h, y) >= min(h.w, y.w) for y in self.rows[bisect.bisect_left(self.times, t)] if y.kind in TAPS)
        return 3 * sum(there(p, q.t) and there(q, p.t) for p, q in zip(c, c[1:])) >= len(c) - 1

    def struck(self, r): return [h for h in r if h.kind in TAPS and id(h) not in self.rubbed]


# ---- runs of notes ----

def over(p, q): return max(0, min(p.b, q.b) - max(p.a, q.a))
def pace(c): return (c[-1].s - c[0].s) / (len(c) - 1)
def wide(c): return sum(h.w for h in c) / len(c)
def far(c): return abs(c[-1].m - c[0].m)


def even(c, x, by=1.35):
    """Whether x comes after the run c in its time."""
    if len(c) < 2: return True
    p, q = c[-1].s - c[-2].s, x.s - c[-1].s
    return q <= p * by and p <= q * by


def climbs(c, x):
    """Whether x goes on the stair c, the same way."""
    d = x.m - c[-1].m
    return 0.9 <= abs(d) <= 6 and (len(c) < 2 or (c[-1].m - c[-2].m) * d > 0) and even(c, x, 1.6)


def turns(c, x):
    """Whether x goes on the alternation c: back on the place before the last one. The pair may drift."""
    if 2 * over(c[-1], x) > min(c[-1].w, x.w): return False
    return len(c) < 2 or abs(c[-2].m - x.m) <= 3 and over(c[-2], x) > 0 and even(c, x)


def chains(hits, ok, most, least):
    """Runs in which each hit follows the one before within `most` seconds and ok(run, hit) lets it: each goes on the longest
    run that takes it, and may begin one of its own. Of runs that share most of their hits the longest is kept."""
    out, live = [], []
    for x in hits:
        near = []
        for c in live: (near if x.s - c[-1].s <= most + 1e-4 else out).append(c)
        live, best = near, None
        for c in live:
            if c[-1].t < x.t and (best is None or len(c) > len(best)) and ok(c, x): best = c
        if best is not None: best.append(x)
        if best is None or len(live) < 24: live.append([x])
    used, kept = set(), []
    for c in sorted((c for c in out + live if len(c) >= least), key=lambda c: -len(c)):
        if 2 * sum(id(x) in used for x in c) > len(c): continue
        used.update(map(id, c)); kept.append(c)
    return sorted(kept, key=lambda c: c[0].t)


def swift(dt, ordinary, by=3, most=6.0):
    """How much harder than at an ordinary spacing: 1 there, more when closer."""
    return min(most, (ordinary / max(dt, 0.01)) ** by)


def passage(kind, hits, load):
    """hits in order of time; load: what all of them together are worth."""
    return Passage(kind, hits[0].t, hits[-1].t, tuple(sorted({h.hand for h in hits})), len(hits), load / len(hits))


def gather(kind, marks, least=1):
    """Passages of single moments: (a hit, what it is worth)."""
    out, run = [], []
    for m in sorted(marks, key=lambda m: m[0].s):
        if run and (m[0].s - run[-1][0].s >= JOIN or m[0].s - run[0][0].s > LONG): out.append(run); run = []
        run.append(m)
    return [passage(kind, [h for h, _ in r], sum(w for _, w in r)) for r in out + [run] if len(r) >= least]


def joined(v, passages):
    """Those near each other as one."""
    out = []
    for p in sorted(passages, key=lambda p: (p.start, p.end)):
        q = out[-1] if out else None
        if q and v.sec(p.start) - v.sec(q.end) < JOIN and v.sec(p.end) - v.sec(q.start) <= LONG:
            n = q.count + p.count
            q.strength = (q.strength * q.count + p.strength * p.count) / n
            q.end, q.count, q.hands, q.spread = max(q.end, p.end), n, tuple(sorted({*q.hands, *p.hands})), q.spread + p.spread
        else: out.append(p)
    return out


def beside(v, c):
    """Whether there is something to do beside the keys of the run c, where it is just then: strikes, or a long note half of the time."""
    first, held = bisect.bisect_right(v.times, c[0].t), 0
    for p, q in zip(c, c[1:]):
        lo, hi, last = min(p.a, q.a) + 1, max(p.b, q.b) - 1, bisect.bisect_left(v.times, q.t)
        if any(h.b <= lo or h.a >= hi for r in v.rows[first:last + (q is not c[-1])] for h in r): return True
        held += any(b <= lo or a >= hi for a, b, *_ in v.on[last])
        first = last + 1
    return 2 * held >= len(c) - 1


# ---- the techniques: each rule takes the View and gives passages ----

def dragged(v):
    """米粒大划 and 搓: quicker is harder, and so is something else to do meanwhile."""
    out = []
    for kind, runs, ordinary in (('Tap Slides', v.slides, 0.045), ('Train', v.rubs, 0.07)):
        for c in runs:
            mine = set(map(id, c))
            i, j = bisect.bisect_left(v.times, c[0].t), bisect.bisect_right(v.times, c[-1].t)
            busy = any(id(h) not in mine for r in v.rows[i:j] for h in r) or any(v.on[i:j])
            short = kind == 'Train' and c[0].kind == 'FLK' and len(c) < 5   # three or four flicks hardly make a train
            out.append(passage(kind, c, len(c) * swift(pace(c), ordinary, 0.5) * (1.25 if busy else 1) * (0.5 if short else 1)))
    return out


def on_lanes(hits): return sum(h.w >= 2 and h.a // 4 == (h.b - 1) // 4 for h in hits) >= 0.9 * len(hits)


def repeats(rows):
    """The share of these rows that have a key where the row before had one."""
    return sum(any(over(p, q) >= 0.6 * min(p.w, q.w) for p in a for q in b) for a, b in zip(rows, rows[1:])) / (len(rows) - 1)


def streams(v):
    """4K and 键盘: single keys and pairs in quick rows, six rows at a time: on the four lanes, or off them or narrow. Keys as wide as
    a lane that lie off the lanes are 4K too, but less so, where they come so quickly that nobody aims at each."""
    runs, run = [], []
    for r in map(v.struck, v.rows):
        if not r or len(r) > 3 or any(h.w > 5 for h in r): continue
        if run and r[0].s - run[-1][0].s > 0.14: runs.append(run); run = []
        run.append(r)
    lane, off = {}, {}
    for run in runs + [run]:
        for i in range(0, len(run) - 3, 3):   # (so that most rows are in two of them)
            rows = run[i:i + 6]
            hits = [h for r in rows for h in r]
            middles = sorted({h.m for h in hits})
            places = 1 + sum(q - p > 1.2 for p, q in zip(middles, middles[1:]))
            if places < 3: continue
            dt, w = (rows[-1][0].s - rows[0][0].s) / (len(rows) - 1), wide(hits)
            same, lanes = repeats(rows), places <= 4 and on_lanes(hits)
            if w >= 3.3 and same <= 0.3 and dt <= (0.115 if lanes else 0.065): share(lane, hits, len(hits) / 2 * swift(dt, 0.1, 0.5) * (1 if lanes else 0.4))
            narrow = float(w <= 3.5) if lanes else 1 if w <= 3.8 else 0.2 if w <= 4.2 else 0.1
            if narrow and same < 1:
                most = max(len({round(h.m) for h in hits if h.hand == side}) for side in (0, 1))   # places of one hand
                pairs = sum(len(r) > 1 for r in rows) / len(rows)
                share(off, hits, len(rows) / 2 * swift(dt, 0.1, 1) * narrow * (1 - same) * (1 - pairs / 2) * (1.3 if most > 2 else 1))
    chord_streams(v, lane)
    return gather('4k', lane.values()) + gather('Keyboard', off.values())


def chord_streams(v, lane):
    """The rest of 4K, into lane: chords on the four lanes with single keys between them, of eight notes a second and more, slower row by
    row than a stream. The more of a chord stays where the last one was, the less: that is 叠."""
    runs, run = [], []
    for r in map(v.struck, v.rows):
        if not r: continue
        fits = len(r) <= 4 and all(2 <= h.w <= 5 for h in r)
        if run and (not fits or r[0].s - run[-1][0].s > 0.23): runs.append(run); run = []
        if fits: run.append(r)
    for run in runs + [run]:
        for i in range(0, len(run) - 3, 3):
            rows = run[i:i + 6]
            hits = [h for r in rows for h in r]
            middles = sorted({h.m for h in hits})
            if not on_lanes(hits) or wide(hits) < 3.3 or sum(q - p > 1.2 for p, q in zip(middles, middles[1:])) < 2: continue
            gaps = [q[0].s - p[0].s for p, q in zip(rows, rows[1:])]
            density = (len(hits) - len(rows[-1])) / sum(gaps)
            if density < 8 or sum(len(r) > 1 for r in rows) < 0.3 * len(rows): continue
            if max(gaps) <= 0.14 and sum(gaps) <= 0.115 * len(gaps) and max(map(len, rows)) <= 3 and repeats(rows) <= 0.3: continue   # (a stream: it has its share)
            at = [{h.a // 4 for h in r} for r in rows]
            stays = sum(len(p & q) / len(q) for p, q in zip(at, at[1:])) / len(gaps)
            share(lane, hits, 0.7 * len(hits) / 2 * swift(1 / density, 0.1, 1) * (1 - stays))


def share(marks, hits, load):
    """Load of a few hits together into marks {id: (hit, worth)}: the same to each."""
    for h in hits: marks[id(h)] = (h, marks.get(id(h), (h, 0.0))[1] + load / len(hits))


def trills(v):
    """交互: two places in turn, by two hands."""
    return [passage('Trill', c, (len(c) - 2) * swift(pace(c), 0.1, 4)) for c in chains(v.taps, turns, 0.13, 4)
        if any(p.hand != q.hand for p, q in zip(c, c[1:])) and not v.chorded(c)]


def split_trills(v):
    """单手交互: two places in turn by one hand, with something beside them for the other."""
    out = []
    near = lambda c, x: turns(c, x) and max(c[-1].b, x.b) - min(c[-1].a, x.a) <= 9   # (what a hand reaches where it is just then: the pair may drift)
    for side in (0, 1):
        for c in chains([h for h in v.taps if h.hand == side], near, 0.13, 4):
            if pace(c) <= 0.115 and beside(v, c) and not v.chorded(c): out.append(passage('Split Trill', c, (len(c) - 3) * swift(pace(c), 0.1)))
    return out


def rolls(v):
    """楼梯: three or more one way, too quick to step through; a stair at an ordinary 1/16 counts for little."""
    return [passage('Rolls', c, (len(c) - 1) * swift(pace(c), 0.0675, 4, 3)) for c in chains(v.taps, climbs, 0.13, 3) if wide(c) >= 2.5 and not v.chorded(c)]


def columns(v):
    """纵连: one place, too quick for one hand: the hands take turns on it, three times or more."""
    marks, run = [], []   # run: [(hit, worth)]
    for p, r in zip(v.rows, v.rows[1:] + [[]]):
        dt = r[0].s - p[0].s if r else 9
        pairs = [(x, y) for x in v.struck(p) for y in v.struck(r) if 2 * over(x, y) >= min(x.w, y.w) and max(x.w, y.w) <= 1.8 * min(x.w, y.w)] if 0.0675 < dt <= 0.13 else []
        x, y = pairs[0] if pairs else (None, None)
        still = len(run) < 2 or y and 2 * over(run[-2][0], y) >= min(run[-2][0].w, y.w)   # (a stair of wide keys walks away)
        if pairs and still and all(x.hand != y.hand for x, y in pairs):
            run = (run or [(x, 0.0)]) + [(y, swift(dt, 0.1, 2))]
            continue
        if len(run) >= COLUMN: marks += run
        run = []
    return gather('Tateren', marks)


def follow(marks, x, y, worth):
    """Hit y, that comes hard on x, into marks {id: (hit, worth)}; x is there too, for nothing if nothing came before it."""
    marks.setdefault(id(x), (x, 0.0))
    marks[id(y)] = (y, worth)


def again(p, r, side):
    """(first hit in row p, first in row r) of a hand that strikes in r on the keys it struck in p, or None."""
    a, b = [h for h in p if h.hand == side], [h for h in r if h.hand == side]
    if a and b and sum(over(x, y) for x in a for y in b) >= 0.75 * min(sum(h.w for h in a), sum(h.w for h in b)): return a[0], b[0]


def jacks(v):
    """叠: a hand on the same keys from one row to the next."""
    marks = {}
    for p, r in zip(v.rows, v.rows[1:]):
        dt = r[0].s - p[0].s
        if not 0.0675 < dt <= 0.3: continue
        for side in (0, 1):
            pair = again(p, r, side)
            mine = [h for h in r if h.hand == side]
            if pair and any(h.kind != 'FLK' for h in mine) and not any(id(h) in v.rubbed for h in mine): follow(marks, *pair, swift(dt, 0.15, 4))
    return gather('Jacks', marks.values())


def crossings(v):
    """出张: a SLIDE carries a hand to the other side and something is struck behind it, the sooner the harder; or the hands cross."""
    worth = {}
    for x in v.longs:
        m0 = x.cell + x.width / 2
        if x.kind != 'SLD' or 7 <= m0 <= 9: continue
        begun, end = v.sec(x.tick), v.sec(x.end)
        for i in range(bisect.bisect_right(v.times, x.tick), len(v.rows)):
            r = v.rows[i]
            if r[0].s > end + 0.2: break
            c, w = x.source.at(min(r[0].t, x.end))
            gone = (c + w / 2 - m0) * (1 if m0 < 7 else -1)
            if w >= 9 or gone < 4: continue
            behind = [h for h in r if h.w < 9 and (h.b <= c + 0.5 if m0 < 7 else h.a >= c + w - 0.5)]
            if behind: worth[i] = max(worth.get(i, (0,))[0], min(3, gone / 6 / max(0.15, r[0].s - begun)) ** 0.5), behind[0]
    for i, (r, on) in enumerate(zip(v.rows, v.on)):
        crossed = [h for h in r if h.x.crossed]
        if not crossed: continue
        load = min(3, 0.25 / max(0.05, r[0].s - v.rows[i - 1][0].s if i else 1)) ** 0.5
        left, right = ([a + b for a, b, side, _ in on if side == hand] for hand in (0, 1))
        if left and right and max(left) > min(right): load *= SWAPPED
        if any(len({(a, b) for a, b, side, _ in on if side != h.hand}) > 1 for h in crossed): load *= PINNED
        worth[i] = worth.get(i, (0,))[0] + load, crossed[0]
    return gather('Xhanding', [(h, w) for w, h in worth.values()])


def circles(v):
    """布: a flick up beside a key that brings the hand down, again and again on one side."""
    going = []
    for r in v.rows:
        for h in r:
            if h.kind != 'FLK' or h.w > 10 or id(h) in v.rubbed: continue
            near = [y for y in r if y is not h and min(abs(y.a - h.b), abs(h.a - y.b)) <= 1]
            worth = (3.0 if any(y.down for y in near) else 0.7 if near else 0.5) if h.up else 0.3 if any(y.up and y.kind != 'FLK' for y in near) else 0
            if not worth: continue
            run = max((c for c in going if 0.12 <= h.s - c[-1][0].s <= 0.8 and abs(c[-1][0].m - h.m) <= 3), key=len, default=None)
            if run: run.append((h, worth))
            else: going.append([(h, worth)])
    return [passage('USAO', [h for h, _ in c], sum(w for _, w in c) * swift(pace([h for h, _ in c]), 0.35, 1, 3)) for c in going if len(c) > 1]


def alone(v):
    """Where one hand goes up and the other has to strike a chord by itself right after, three times or more: [[(row with the AIR, 0: the
    left side goes up, 1: the right)]]. Who has not learnt which hand goes when lifts both of them at each chord (强抬), which wears out."""
    out, run = [], []
    for i, (r, below, on) in enumerate(zip(v.rows, v.rows[1:], v.rows[2:])):
        up, flat = [h for h in r if h.up], [h for h in r if not h.up]
        if not up or not flat or all(h.kind == 'FLK' for h in up): continue
        if not (0.07 <= below[0].s - r[0].s <= ALONE and 0.07 <= on[0].s - below[0].s <= ALONE): continue
        if len(below) < 2 or max(h.b for h in below) - below[0].a < 8 or any(h.up for h in below) or all(id(h) in v.rubbed for h in below): continue
        if min(h.a for h in flat) >= max(h.b for h in up) - 0.5: side = 0
        elif max(h.b for h in flat) <= min(h.a for h in up) + 0.5: side = 1
        else: continue
        if run and r[0].s - v.rows[run[-1][0]][0].s > 0.8: out.append(run); run = []
        run.append((i, side))
    return [c for c in out + [run] if len(c) >= 3]


def forced(v):
    """Where both hands are sooner lifted at each chord (强抬) than told apart: alone() with no order in the sides that go
    up, where at one lift in five or more a side goes more or fewer times in a row than the other did before it.
    {(tick, side): efforts of an arm} beyond v's way."""
    phrases = []
    for run in alone(v):
        if phrases and v.rows[run[0][0]][0].s - v.rows[phrases[-1][-1][-1][0]][0].s <= 2: phrases[-1].append(run)
        else: phrases.append([run])
    ups, struck = {(t, side) for t, side, _ in v.lifts}, {(r[0].t, h.hand) for r in v.rows for h in r}
    out = {}
    for phrase in phrases:
        rows = [[len(list(g)) for _, g in itertools.groupby(side for _, side in run)] for run in phrase]
        if 5 * sum(a != b for x in rows for a, b in zip(x, x[1:])) < sum(map(len, phrase)): continue
        for i, _ in (x for run in phrase for x in run):
            t, below, on = (r[0].t for r in v.rows[i:i + 3])
            over = any(l.points[0][0] == t and l.points[-1][0] > below for l in v.chart.lines)   # the AIR goes on: they go up to it again
            for side in (0, 1):
                for u, lift, strike in ((t, True, False), (below, over, True), (on, False, over)):
                    out[u, side] = max(out.get((u, side), 0.0), 2.0 * (lift and (u, side) not in ups) + 1.0 * (strike and (u, side) not in struck))
    return {k: x for k, x in out.items() if x}


def seesaws(v):
    """Cyaegha配置: both sides, one of them with an AIR; the middle; both sides, the AIR on the other one; the middle ... And the same with
    chords for the middle (alone()): harder where the side changes, and where it does not do so as regularly as before."""
    runs, run = [], []
    for r in v.rows:
        up = [h for h in r if h.up]
        apart = len(r) > 1 and max(h.b for h in r) - r[0].a >= 8 and r[0].m < 8 < r[-1].m and not any(h.a <= 7 and h.b >= 9 for h in r)
        what = ('L' if up[0].m < 8 else 'R') if apart and up else 'C' if all(4 <= h.m <= 12 for h in r) else ''
        if run and what and (what == 'C') != (run[-1][1] == 'C') and 0.09 <= r[0].s - run[-1][0].s <= 0.55: run.append((r[0], what)); continue
        runs.append(run)
        run = [(r[0], what)] if what in ('L', 'R') else []
    out = []
    for run in runs + [run]:
        if len(run) < 3: continue
        hits, sides = [h for h, _ in run], [w for _, w in run if w != 'C']
        swaps = sum(a != b for a, b in zip(sides, sides[1:]))
        out.append(passage('Cyaegha', hits, (2 * swaps + 0.3 * len(run)) * swift(pace(hits), 0.18, 1)))
    for run in alone(v):
        load, swaps = 0.0, [None] + [a != b for (_, a), (_, b) in zip(run, run[1:])]
        for k, (i, _) in enumerate(run): load += 0.6 * (1 + bool(swaps[k]) + (k > 1 and swaps[k] != swaps[k - 1])) * swift(v.rows[i + 1][0].s - v.rows[i][0].s, 0.18, 1)
        out.append(passage('Cyaegha', [v.rows[j][0] for i, _ in run for j in (i, i + 1)], load))
    return out


def small_notes(v):
    """米粒: keys two wide or less; an ExTAP forgives the time."""
    along = {id(h) for c in v.slides for h in c}
    marks, last, now = [], -9.0, -9.0
    for h in v.hits:
        if h.s > now: last, now = now, h.s
        if h.w <= 2 and h.kind in TAPS and id(h) not in along: marks.append((h, (0.5 if h.kind == 'CHR' else 1.5) * (1.5 if h.w < 2 else 1) * (1 + swift(now - last, 0.1, 2, 2))))
    return gather('Small Notes', marks)


def anchors(v):
    """锁手: struck by the hand that holds a narrow long note, or right beside one while the other hand has its own to do; most when both."""
    marks = []
    for i, (r, on) in enumerate(zip(v.rows, v.on)):
        held = [o for o in on if o[1] - o[0] <= 8]
        for h in r if held else ():
            if id(h) in v.rubbed or h.x.both: continue
            mine = [o for o in held if o[2] == h.hand]
            tied = any(max(h.a - b, a - h.b) <= 2 and not (h.a <= a and h.b >= b and h.w >= 12) and elsewhere(v, i, h, a, b, x) for a, b, _, x in held)
            if not mine and not tied: continue
            long = max(v.sec(x.end) - v.sec(x.tick) for *_, x in mine or held)
            marks.append((h, (1.0 if mine and tied else 0.5) * (0.5 if h.kind == 'FLK' else 1) * min(1, long / 0.6)))
    return gather('Anchor Hold', marks)


def elsewhere(v, i, hit, a, b, held):
    """Whether something is to be done away from the long note on a-b, at row i or just before it."""
    if any(max(h.a - b, a - h.b) > 2 for h in v.rows[i] if h is not hit) or any(x is not held and abs(p + q - a - b) > 8 for p, q, _, x in v.on[i]): return True
    j = i - 1
    while j >= 0 and hit.s - v.rows[j][0].s < 0.25:
        if any(max(h.a - b, a - h.b) > 2 for h in v.rows[j]): return True
        j -= 1
    return False


def worn(level, s, until):
    """((second, how much of it goes beyond what an arm can do for long), ...) from s, where its level is so high, on."""
    out = []
    while until - s > 1e-6:
        d = min(until, int(s) + 1) - s
        out.append((int(s), max(0.0, level * math.exp(-d / 2 / TIRED) - RESTED) ** WEARY * d))   # (as it is halfway)
        level, s = level * math.exp(-d / TIRED), s + d
    return tuple(out)


def stamina(v):
    """体力: what an arm does a second over the last TIRED seconds or so, beyond RESTED, for as long as it does. A stroke is one effort,
    a wide one up to 1.2, the same keys again and a lift two, what is rubbed a quarter. Lifts are what most do (forced())."""
    acts = ([], [])
    for i, r in enumerate(v.rows):
        for side in (0, 1):
            mine = [h for h in r if h.hand == side]
            if not mine: continue
            jack = i and r[0].s - v.rows[i - 1][0].s < 0.3 and again(v.rows[i - 1], r, side)
            effort = (2 if jack else 1) * min(2, sum(h.w for h in mine) / 4) ** 0.25
            acts[side].append((r[0].s, r[0].t, effort * (0.25 if all(id(h) in v.rubbed for h in mine) else 1)))
    for t, side, s in v.lifts: acts[side].append((s, t, 2.0))
    for (t, side), effort in forced(v).items(): acts[side].append((v.sec(t), t, effort))
    marks = []
    for side in (0, 1):
        level = before = 0.0
        mine = sorted(acts[side])
        for (s, t, effort), after in zip(mine, [s for s, *_ in mine[1:]] + [math.inf]):
            level, before = level * math.exp((before - s) / TIRED) + effort / TIRED, s
            if level > RESTED: marks.append((s, t, side, worn(level, s, min(after, s + TIRED * math.log(level / RESTED)))))
    out, run = [], []
    for m in sorted(marks) + [(math.inf, 0, 0, ())]:
        if run and (m[0] - run[-1][0] > 2 or m[0] - run[0][0] > LONG):
            each = tuple(x for m in run for x in m[3])
            out.append(Passage('Stamina', run[0][1], run[-1][1], tuple(sorted({x[2] for x in run})), len(run), sum(x for _, x in each) / len(run), each)); run = []
        run.append(m)
    return out


def scrolls(v):
    """特效, a hint only: the scroll runs slow, stands, goes back or races while there is something to strike."""
    out = []
    for t, d, speed in v.chart.sfl:
        if 0.75 <= speed <= 1.34: continue
        hits = [h for r in v.rows[bisect.bisect_left(v.times, t):bisect.bisect_right(v.times, t + max(d, RES // 8))] for h in r]
        if hits: out.append(passage('Gimmick', hits, len(hits) * min(3, abs(math.log2(max(speed, 0.125))))))
    return out


# ---- what the tags do not name ----

def speed(v):
    """手速: rows under a tenth of a second apart, and strokes of one hand under 0.16, which wear more."""
    marks, last, hands = [], None, [None, None]
    for r in v.rows:
        r = [h for h in r if id(h) not in v.rubbed]
        if not r: continue
        if last is not None and r[0].s - last < 0.035: last = r[0].s; continue   # (a chord drawn askew is one moment)
        load = swift(r[0].s - last, 0.085, 6, 4) if last is not None else 0.0
        for side in {h.hand for h in r}:
            if hands[side] is not None and r[0].s - hands[side] <= 0.16: load += 1.5
            hands[side] = r[0].s
        last = r[0].s
        if load >= 0.1: marks.append((r[0], load))
    return gather('speed', marks, 4)


def chords(v):
    """多押: rows of three and more, a hand spread over two keys or more (张手), and most of all one that strikes two again at once."""
    marks, last = [], [(-9.0, 0), (-9.0, 0)]   # of each hand: when it struck last, how many keys
    for r in v.rows:
        more = max(0, len(r) - 2)
        for side in (0, 1):
            mine = [h for h in r if h.hand == side]
            if not mine: continue
            (s, n), last[side] = last[side], (r[0].s, len(mine))
            span = max(h.b for h in mine) - mine[0].a if len(mine) > 1 else 0
            load = more + (max(0, span - 4) / 3 if span >= 6 else 0) + (2 * swift(r[0].s - s, 0.2, 1, 3) if len(mine) > 1 < n and r[0].s - s < 0.3 else 0)
            if load: marks.append((mine[0], load)); more = 0
    return gather('chords', marks)


def lifts(v):
    """抬手: a hand goes up, the sooner again the harder; and keys that bring it down."""
    marks, last = [], [-9.0, -9.0]
    for t, side, s in v.lifts:
        gap, last[side] = s - last[side], s
        if gap >= 0.1: marks.append((s, t, side, min(3, 0.4 / gap)))   # (dragged along a row of AIRs it goes up once)
    for r in v.rows:
        for h in [h for h in r if h.down][:1]: marks.append((h.s, h.t, h.hand, 0.7))
    return [Passage('AIR', t, t, (side,), 1, worth) for _, t, side, worth in marks]


def rhythm(v):
    """变拍: the spacing changes, most of all to one that is not half or double."""
    marks = []
    for o, p, q in zip(v.rows, v.rows[1:], v.rows[2:]):
        a, b, short, long = p[0].t - o[0].t, q[0].t - p[0].t, *sorted((p[0].s - o[0].s, q[0].s - p[0].s))
        if a == b or short <= 0.045 or long > 0.6: continue
        x = abs(math.log2(a / b))
        marks.append((p[0], (1 if abs(x - round(x)) > 0.05 else 0.4) * swift(short, 0.2, 1, 2)))
    return gather('rhythm', marks)


def one_way(p):
    """The stretches of a path [(tick, place, seconds)] in which it does not turn, each within a second: [(first point, last)]."""
    out, i = [], 0
    while i < len(p) - 1:
        j = i + 1
        while j + 1 < len(p) and (p[j + 1][1] - p[j][1]) * (p[j][1] - p[i][1]) >= 0 and p[j + 1][2] - p[i][2] < 1: j += 1
        out.append((p[i], p[j]))
        i = j
    return out


def moves(v):
    """大移动: a hand strikes four keys or more from where it just was, or two when it goes there through the air;
    or a SLIDE carries it as far one way within a second, unless it only shakes (SHAKE)."""
    out, ends, busy = [], ([], []), [-9.0, -9.0]   # ends: where each hand lets go of its long notes
    for x in v.longs:
        for (_, hand, _), t in zip(x.held, [h[0] for h in x.held[1:]] + [x.end]):
            c, w = x.source.at(t)
            ends[hand].append((v.sec(t), c, c + w))
        if x.kind != 'SLD': continue
        ways = one_way([(q[0], q[1] + q[2] / 2, v.sec(q[0])) for q in x.source.points])
        for i, ((t, a, begun), (u, b, end)) in enumerate(ways):
            far, dt = abs(b - a), end - begun
            shaken = far < 6 and any((q[1] - p[1]) * (a - b) >= far * far / 2 and q[2] - p[2] + dt <= SHAKE for p, q in ways[max(0, i - 1):i + 2])   # (back at least half of it)
            hand = [h[1] for h in x.held if h[0] <= t][-1]
            if far >= 4 and dt < 1 and not shaken and begun >= busy[hand] - 1e-6:   # (of several at once a hand follows one)
                busy[hand] = end
                out.append(Passage('move', t, u, (hand,), 1, 0.3 * (far - 1) / 3 * swift(dt, 0.3, 1, 3) * min(1, dt / 0.08) ** 2))   # (a scribble is not followed)
    ups = [sorted(s for _, side, s in v.lifts if side == hand) for hand in (0, 1)]
    last, k = [None, None], [0, 0]
    for e in ends: e.sort()
    for r, on in zip(v.rows, v.on):
        s = r[0].s
        for side in (0, 1):
            while k[side] < len(ends[side]) and ends[side][k[side]][0] < s:
                last[side] = max(last[side] or (-9.0,), ends[side][k[side]], key=lambda q: q[0]); k[side] += 1
            mine = [h for h in r if h.hand == side]
            if not mine: continue
            before, last[side] = last[side], (s, mine[0].a, max(h.b for h in mine))
            if mine[0].x.both or before is None or s - before[0] > 1 or any(o[2] == side for o in on): continue
            i = bisect.bisect_left(ups[side], before[0])
            least = 2 if i < len(ups[side]) and ups[side][i] < s else 4
            gap = max(mine[0].a - before[2], before[1] - last[side][2])
            if gap >= least: out.append(Passage('move', r[0].t, r[0].t, (side,), 1, (gap - least + 1) / 3 * swift(s - before[0], 0.3, 1, 3)))
    return out


def holds(v):
    """长条: what is struck while long notes are held, the more of them the more, and more on the keys of one (敷)."""
    return gather('holds', [(h, min(3, len(on)) + 1.0 * any(h.a < b and a < h.b for a, b, *_ in on)) for r, on in zip(v.rows, v.on) if on for h in r])


RULES = (dragged, streams, trills, split_trills, rolls, columns, jacks, crossings, circles, seesaws, small_notes, anchors, stamina, scrolls,
    speed, chords, lifts, rhythm, moves, holds)


# ---- together ----

def find(chart, perf, view=None):
    """The passages of a chart (perf: fingers.perform(chart)), in order of time."""
    v = view or View(chart, perf)
    found = {}
    for rule in RULES if v.rows else ():
        for p in rule(v): found.setdefault(p.kind, []).append(p)
    out = [p for k in found for p in joined(v, found[k])]
    for p in out: p.strength /= ORDINARY.get(p.kind, 1)
    return sorted(out, key=lambda p: (p.start, p.kind))


def points(chart, passages):
    """What each passage adds to the dimension of its kind, in the order given: strength times count, spread
    over its seconds; of one kind the fullest second counts whole and each further one HARDEST (LASTING) of the one before."""
    out = [0.0] * len(passages)
    for kind in {p.kind for p in passages}:
        seconds = {}
        for i, p in enumerate(passages):
            if p.kind != kind: continue
            a, b = chart.seconds(p.start), chart.seconds(p.end)
            there = p.spread or [(int(a) + k, 1) for k in range(int(b - a) + 1)]
            each = p.strength * p.count / sum(x for _, x in there)
            for k, x in there: seconds.setdefault(k, []).append((i, each * x))
        for k, second in enumerate(sorted(seconds.values(), key=lambda x: -sum(w for _, w in x))):
            for i, w in second: out[i] += w * LASTING.get(kind, HARDEST) ** k
    return out


def dimensions(chart, perf, passages=None):
    """{kind: how much of it and how hard}, 0 where there is none: all of KINDS but HINTS."""
    passages = find(chart, perf) if passages is None else passages
    out = {k: 0.0 for k in KINDS if k not in HINTS}
    for p, x in zip(passages, points(chart, passages)):
        if p.kind in out: out[p.kind] += x
    return out


# ---- for a picture: the names that say most ----

# A stretch that is one of these is also, but needs not be called, the ones after it.
EXPLAINS = {
    'Tap Slides': ('speed', 'Small Notes', 'Keyboard', '4k', 'Rolls', 'Stamina', 'rhythm', 'move'), 'Train': ('speed', 'Small Notes', 'Jacks', 'Tateren', 'Keyboard', 'Stamina', 'rhythm'),
    'Tateren': ('Jacks', 'Trill', 'speed', 'Stamina'), 'Split Trill': ('Trill', 'Keyboard', '4k', 'speed', 'Stamina'), 'Trill': ('Keyboard', '4k', 'speed', 'Stamina'),
    'Rolls': ('Keyboard', '4k', 'speed', 'Stamina', 'move'), '4k': ('Keyboard', 'speed', 'Stamina', 'move'), 'Keyboard': ('speed', 'Stamina', 'move'), 'Jacks': ('speed', 'Stamina', 'chords'),
    'USAO': ('AIR', 'Stamina', 'move'), 'Cyaegha': ('AIR', 'Stamina', 'move'), 'Xhanding': ('move', 'holds'), 'Anchor Hold': ('holds',), 'speed': ('Stamina',), 'move': ('AIR',)}
GENERAL = ('Stamina', 'speed', 'chords', 'AIR', 'rhythm', 'move', 'holds')   # in every chart: worth a word only where harder than ordinary, the others from 0.3 on
LEAST = 4            # ordinary notes' worth: a passage with less is not worth a word either


def worth_naming(passages):
    """Those of find() to name on a picture: without the HINTS, the slight ones, and without those that a more specific technique,
    at least a third as hard, explains for half of their length or more."""
    kept = [p for p in passages if p.kind not in HINTS and p.strength * p.count >= LEAST and p.strength >= (1 if p.kind in GENERAL else 0.3)]
    out = []
    for p in kept:
        spans = sorted((max(p.start, q.start), min(p.end, q.end)) for q in kept
            if p.kind in EXPLAINS.get(q.kind, ()) and 3 * q.strength >= p.strength and q.start <= p.end and q.end >= p.start)
        covered, upto = 0, p.start
        for a, b in spans: covered += max(0, b - max(a, upto)); upto = max(upto, b)
        if not spans or 2 * covered < p.end - p.start: out.append(p)
    return out


def describe(p):
    return f"{p.start / RES:.2f}-{p.end / RES:.2f} {'LR' if len(p.hands) > 1 else 'LR'[p.hands[0]]} ×{p.count} 强度 {p.strength:.2f}"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0], epilog=' '.join(f'{k}={n}' for k, n in KINDS.items()))
    ap.add_argument('charts', nargs='+'); ap.add_argument('--all', action='store_true', help='every passage, in order of time')
    ap.add_argument('--kind', action='append', metavar='NAME', help='this technique only'); ap.add_argument('--top', type=int, default=4, help='passages shown a technique (default 4)')
    a = ap.parse_args()
    names = {**{n.lower(): k for k, n in KINDS.items()}, **{k.lower(): k for k in KINDS}}
    unknown = [k for k in a.kind or () if k.lower() not in names]
    if unknown: ap.error(f"no such technique: {', '.join(unknown)}")
    wanted = [names[k.lower()] for k in a.kind] if a.kind else list(KINDS)
    from fingers import perform
    for path in a.charts:
        chart = load_c2s(path)
        perf = perform(chart)
        found = [p for p in find(chart, perf) if p.kind in wanted]
        worth = points(chart, found)
        if len(a.charts) > 1: print(path)
        if a.all:
            for p, x in zip(found, worth): print(f'{KINDS[p.kind]:<10}{describe(p)}  {x:.1f} 分')
        for k in wanted:
            mine = sorted(((x, p) for p, x in zip(found, worth) if p.kind == k), key=lambda x: -x[0])
            if mine: print(f"{KINDS[k]} {sum(x for x, _ in mine):.0f}{'（只作提示）' if k in HINTS else ''}  {len(mine)} 处，最多的：" + '；'.join(f'{describe(p)} {x:.0f} 分' for x, p in mine[:a.top]))


if __name__ == '__main__':
    main()
