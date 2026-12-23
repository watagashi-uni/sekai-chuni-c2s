"""Turns the raw numbers of patterns.dimensions() into marks: how much of each technique a chart has, beside official charts.

score() gives two marks a technique:
  score      0-100, against all official charts of 12 and up: what a reader of one chart needs. 0: none of it, 1: a trace
             (under SLIGHT). From there on evenly over the charts that have it, so 50 is more than half of those, 80 more
             than four in five, 95 more than all but one in twenty. It mostly rises with the constant.
  relative   -50 to +50, against official charts of about the same constant: what tells players apart. 0 is the middle one,
             +30 more than four in five of them, +45 more than all but one in twenty. Where most charts have none of a
             technique, having none is a little below 0 and having it far above. Over the last level (15.5) the
             charts are too few: there it is still compared with that one, so a little high.
Print whole numbers: other official charts would move relative by 2 (4 from 15.4 up), the constant being only an
estimate by 4, and by 7 or 8 for speed, Stamina and Rolls, which rise fastest with the constant.

fit() makes the table score() reads. It holds no chart: only shares and quantiles of groups, each the mean of MANY charts
or more. axes() sums the marks up for a radar, tags() names what the players' sheet would (Chunithm Chart Codex),
unusual() is what an analysis of a player's scores needs, shown() writes a constant or the 强度 of a place.
"""
import bisect
import math
import statistics
from patterns import KINDS

SLIGHT = 10.0        # ordinary notes' worth: with less a chart hardly has the technique. Of the kinds most charts have none of, players tag 1 chart in
                     # 100 with none, 2 with under 4, 8 with 4 to 10, 20 with 10 to 20
LEAST = 12.0         # charts from this constant on are what "score" compares with; lower ones only steady the lower end of "relative"
LEVEL = 0.5          # about so far from one level of the table to the next; between two, relative goes over evenly
WINDOW = 0.5         # a level looks this far to both sides, the nearer charts counting more: 0.3 to 1 do equally well
ENOUGH = 60          # and further, until so many charts have the technique
FEW = 20             # charts at least from the last level on
MANY = 8             # charts at least in the mean that makes a quantile
GRID = (0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95)   # quantiles kept of all charts that have it
STEPS = (0.05, 0.15, 0.3, 0.5, 0.7, 0.85)                                # and of those of a level
DECIMALS, SIXTEEN = 15.8, 16.5   # from the first on hardly any official chart is there to learn from: no decimals. Above the second: beyond the scale
MEANS = ('分数：0 是没有这种配置，1 是只有一点；再往上是和有这种配置的官方谱（定数 12 以上）比，50 是比一半的谱多，80 是比八成的谱多，95 是比 95% 的谱多。'
    '和同定数的官方谱比：0 是中等，+30 是比八成的谱多，+45 是比 95% 的谱多。')

# For a card, all techniques, those that go together side by side, in each group the surer ones (patterns.RELIABLE) mostly first.
GROUPS = {'手指': ('Trill', 'Split Trill', '4k', 'Rolls', 'Keyboard', 'speed'), '手型': ('Anchor Hold', 'holds', 'Xhanding', 'move'),
    '键型': ('Small Notes', 'Tap Slides', 'Train', 'USAO', 'Cyaegha', 'AIR'), '体力': ('Stamina', 'chords', 'Jacks', 'Tateren'), '节奏': ('rhythm',)}
# For a radar, axes that go together side by side. Not on it: rhythm, which goes with nothing else; speed, which Trill and Rolls tell
# as well; move, which is told poorly.
AXES = {'键盘': ('4k', 'Rolls', 'Keyboard'), '交互': ('Trill', 'Split Trill'), '纵连': ('Jacks', 'Tateren'), '体力': ('Stamina', 'chords'),
    '手型': ('Anchor Hold', 'holds', 'Xhanding'), '米粒': ('Small Notes', 'Tap Slides', 'Train'), '抬手': ('AIR', 'USAO', 'Cyaegha')}
# What a player can be told to be good or bad at. Not 布 and Cyaegha配置, which say little about how good a player is; nor 变拍, which nobody is said to
# be good at, and 多押, where one half of a player's scores says nothing of the other half (r .15). 锁手 and 长条 are one: the two
# marks go together (r .83), so that a player weak in one of them seems weak in both.
UNRATED, TOGETHER = ('USAO', 'Cyaegha', 'rhythm', 'chords'), ('Anchor Hold', 'holds')
ITEMS = {'·'.join(KINDS[t] for t in ts): ts for g in GROUPS.values() for k in g if k not in (*UNRATED, *TOGETHER[1:]) for ts in [TOGETHER if k in TOGETHER else (k,)]}
# Every technique, in the order around the polygon of card.py: those that go together side by side.
AROUND = ('4k', 'Rolls', 'Keyboard', 'speed', 'Trill', 'Split Trill', 'rhythm', 'Jacks', 'Tateren', 'Stamina', 'chords', 'Anchor Hold', 'holds', 'Xhanding', 'move',
    'AIR', 'USAO', 'Cyaegha', 'Train', 'Tap Slides', 'Small Notes')
# A tag is given from this mean of score and relative + 50 on. So as many tagged official charts get it as have it in the sheet;
# about two of three are the same ones, of Stamina, USAO, Cyaegha and Tateren one of two.
TAGS = {'4k': 74, 'Keyboard': 71, 'Jacks': 54, 'Xhanding': 56, 'Trill': 44, 'Rolls': 67, 'Stamina': 87, 'USAO': 79, 'Cyaegha': 90, 'Small Notes': 74,
    'Tap Slides': 50, 'Anchor Hold': 63, 'Split Trill': 53, 'Tateren': 83, 'Train': 52}


# ---- the table ----

def quantiles(xs, at, near=0.02):
    """xs: [(value, weight)]. The values that shares of `at` lie below, each the mean of those `near` it, MANY at least."""
    xs = sorted(xs)
    total, run, place, out = sum(w for _, w in xs), 0.0, [], []
    for _, w in xs: place.append((run + w / 2) / total); run += w
    for p in at:
        nearest = sorted(range(len(xs)), key=lambda i: abs(place[i] - p))
        mine = nearest[:max(MANY, sum(abs(q - p) <= near for q in place))]
        out.append(sum(xs[i][0] * xs[i][1] for i in mine) / sum(xs[i][1] for i in mine))
        if len(out) > 1: out[-1] = max(out[-2:])
    return out


def trend(xs):
    """xs: [(d, y, weight)]. How much y grows with d."""
    w = sum(x[2] for x in xs)
    d, y = (sum(x[i] * x[2] for x in xs) / w for i in (0, 1))
    spread = sum(x[2] * (x[0] - d) ** 2 for x in xs)
    return sum(x[2] * (x[0] - d) * (x[1] - y) for x in xs) / spread if spread > 1e-9 else 0.0


def level(rows, at):
    """Of the charts about the constant `at`: the share that hardly has it (under SLIGHT), the mark for having none, which makes
    the mean of these marks what it should be, and [(log of the raw value, weight)] of the others. All as if every chart
    were at `at`: without that the last level would be the mean of lower ones."""
    def within(wide): return [(c - at, x, 1 - abs(c - at) / wide) for c, x in rows if abs(c - at) < wide - 1e-9]
    wide = WINDOW
    while sum(x >= SLIGHT for _, x, _ in within(wide)) < ENOUGH: wide += 0.1
    here, wider = within(wide), within(2 * wide)
    slope = trend([(d, float(x < SLIGHT), w) for d, x, w in wider])
    without = sum(w * ((x < SLIGHT) - slope * d) for d, x, w in here) / sum(w for *_, w in here)
    without = min(0.99, max(0.0, without))
    trace = [(x / SLIGHT, w) for _, x, w in here if x < SLIGHT]
    trace = sum(x * w for x, w in trace) / sum(w for _, w in trace) if trace else 0.5
    slope = trend([(d, math.log(x), w) for d, x, w in wider if x >= SLIGHT])
    return without, without * max(0.0, 0.5 - trace) / (1 - trace), [(max(math.log(SLIGHT), math.log(x) - slope * d), w) for d, x, w in here if x >= SLIGHT]


def fall(xs, last):
    """How fast the charts beyond the last quantile get fewer: share * (last / x) ** fall."""
    over = [(y - last, w) for y, w in xs if y > last]
    return sum(w for _, w in over) / max(1e-9, sum(y * w for y, w in over))


def short(x): return float(f'{x:.3g}')
def values(logs): return [short(math.exp(y)) for y in logs]


def fit(rows, reliability):
    """rows: [(constant, dimensions of an official chart)], from 12 up, better from 10 up. reliability: patterns.RELIABLE. The table for score(): JSON, no chart in it."""
    rows = [(c, r) for c, r in rows]
    top = max(LEAST + LEVEL, sorted(c for c, _ in rows)[-FEW:][0])   # the last level: no fewer charts from it on
    levels = [LEAST + LEVEL * k for k in range(math.ceil((top - LEAST) / LEVEL - 0.5))] + [top]
    kinds = {}
    for t in rows[0][1]:
        mine = [(c, r[t]) for c, r in rows]
        some = [(math.log(x), 1.0) for c, x in mine if c >= LEAST and x >= SLIGHT]
        if len(some) < ENOUGH: raise ValueError(f'only {len(some)} charts with {t}: too few to compare with, and to hide one of them')
        whole, about = quantiles(some, GRID), [level(mine, at) for at in levels]
        steps = [quantiles(xs, STEPS) for *_, xs in about]
        kinds[t] = {'reliable': reliability.get(t, 0), 'whole': values(whole), 'fall': round(fall(some, whole[-1]), 1),
            'levels': [[round(without, 2), round(none, 2)] + values(q) for (without, none, _), q in zip(about, steps)],
            'falls': round(sum(fall(xs, q[-1]) for (*_, xs), q in zip(about, steps)) / len(levels), 1)}
    table = {'levels': levels, 'kinds': kinds, 'axes': {}}
    marks = [score(r, c, table) for c, r in rows if c >= LEAST]
    for t in kinds: kinds[t]['spread'] = round(statistics.pstdev(m[t]['relative'] for m in marks), 1)   # less where most charts have none of it
    for name, members in AXES.items():
        if not all(t in kinds for t in members): continue
        table['axes'][name] = {m: [round(v, 1) for v in quantiles([(mean(x, members, m), 1.0) for x in marks if m == 'relative' or mean(x, members, m) > 0], GRID)] for m in ('score', 'relative')}
    return table


# ---- the marks ----

def between(x, xs, ys):
    """The line through the points (xs, ys), at x."""
    i = min(max(1, bisect.bisect_right(xs, x)), len(xs) - 1)
    a, b = xs[i - 1], xs[i]
    return ys[i] if b <= a else ys[i - 1] + (ys[i] - ys[i - 1]) * min(1, max(0, (x - a) / (b - a)))


def share(x, at, marks, falls, without=0.0, none=0.0):
    """The share of charts with less than x: `without` have less than SLIGHT, and those with nothing at all get `none`."""
    if x < SLIGHT: return none + (without - none) * x / SLIGHT
    p = 1 - (1 - at[-1]) * (marks[-1] / x) ** falls if x > marks[-1] else between(x, [SLIGHT, *marks], [0, *at])
    return without + (1 - without) * p


def score(raw, constant, table):
    """{technique: {'score': 0 to 100, 'relative': -50 to 50}} of a chart: raw is dimensions() of it."""
    levels, out = table['levels'], {}
    i = min(max(1, bisect.bisect_right(levels, constant)), len(levels) - 1)
    for t, k in table['kinds'].items():
        x = raw.get(t, 0.0)
        near = [share(x, STEPS, k['levels'][j][2:], k['falls'], *k['levels'][j][:2]) for j in (i - 1, i)]
        out[t] = {'score': round(max(1.0, 100 * share(x, GRID, k['whole'], k['fall'])), 1) if x > 0 else 0.0,
            'relative': round(100 * between(constant, levels[i - 1:i + 1], near) - 50, 1)}
    return out


def mean(marks, kinds, which): return sum(marks[t][which] for t in kinds) / len(kinds)


def axes(marks, table):
    """The same two marks for each axis of a radar (AXES), from those of score(): the mean of its techniques, beside that of other charts."""
    out = {}
    for name, kinds in AXES.items():
        if name not in table['axes']: continue   # (without all its techniques)
        s, r = (mean(marks, kinds, m) for m in ('score', 'relative'))
        k = table['axes'][name]
        out[name] = {'score': round(100 * between(s, [0, *k['score'], 100], [0, *GRID, 1]), 1), 'relative': round(100 * between(r, [-50, *k['relative'], 50], [0, *GRID, 1]) - 50, 1)}
    return out


def unusual(marks, table, sets=ITEMS):
    """{name: how much more of it the chart has than others of its constant, in standard deviations} for a player's analysis, of each of ITEMS.
    relative by itself spreads less in some techniques than in others, so equal numbers are not equally unusual."""
    return {name: sum(marks[t]['relative'] / table['kinds'][t]['spread'] for t in ts) / len(ts) for name, ts in sets.items() if all(t in marks for t in ts)}


def shown(level):
    """A constant, or the 强度 of a place (on the same scale), as it is written everywhere: 14.7, 16, 16+."""
    level = round(level, 1)
    return f'{level:.1f}' if level < DECIMALS else '16' if level <= SIXTEEN else '16+'


def tags(raw, constant, table):
    """The tags the players' sheet would give the chart, the clearest first. Gimmick is never among them: patterns.py has no number for it."""
    marks = score(raw, constant, table)
    over = {t: ((marks[t]['score'] + marks[t]['relative'] + 50) / 2 - least) / (100 - least) for t, least in TAGS.items() if t in marks}
    return sorted((t for t in over if over[t] >= 0), key=lambda t: -over[t])
