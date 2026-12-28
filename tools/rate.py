"""Says how hard a c2s is: the constant (定数) the game would likely give it, what it asks for, and where.

  rate.py chart.c2s ...          in words
  rate.py --json chart.c2s ...   all of it, a JSON object a line

The constant comes from the numbers of strain.features() by a regression on official charts of
12 and up (10 to 12 count less): a polynomial of the second degree of their logarithms. rating.json holds its
coefficients, how far it was off on official charts it had not seen, how much higher new charts stand than old ones
with the same numbers (today()), and the tables for the marks of scores.py; no chart is in it. train_rating.py writes it, again after every change to what is counted.

The constant is that of a MASTER chart of the newest version. The one without today() is kept beside it ('among all'): with
that a chart is compared with official ones, whose constants under 14.5 are mostly years old.

The interval is as wide as those errors were for charts of the same level that were just as
unlike the others. That it holds for charts of another make, such as those converted here, is
not known: nobody has given them a constant, and no official chart is as unlike the others as most of them are.

A constant is a mean over the whole chart. No official chart is longer than about LONG seconds, so what an easy
half does to a longer one was never learned: such a chart gets the constant of its hardest stretch beside its own.
"""
import argparse
import json
import math
import sys
import unicodedata
from dataclasses import replace
from functools import lru_cache
from itertools import accumulate
from operator import mul
from pathlib import Path
import scores
import slow
from c2s import RES, Chart, Crush, Line, Long, Note, load_c2s
from fingers import perform
from patterns import KINDS, dimensions, find, points, worth_naming
from strain import costs, features, levels, places

MODEL = Path(__file__).with_name('rating.json')
OFFICIAL = """Official charts are what it was trained on: there it is off by .22 on average, on charts it has not seen by .26 to .28.
So it does not tell which of them are rated too high or too low (诈称)."""
LIMIT = 5.0          # standard deviations: further out makes no difference
LOWEST, HIGHEST = 12.5, 15.4   # below and above these the constant says less
LONG, STRETCH = 175, 140   # seconds: the longest official chart, and how much of a longer one is rated by itself
UNSURE = 0.4         # techniques patterns.RELIABLE puts below this get a question mark
NOTE = '''八成把握：拿没见过的官方谱来估，十张里有八张落在这个范围。转来的谱没有官方定数可以对：它们的写法和官方谱差得远，估得准不准没法直接验证，单张有时会差 0.3～0.4。
强度：只用来比较各处哪里更难，一般比整首的定数高 1 左右。'''

# What the columns of strain.features() count, for the warnings.
CURVE = {'press': '实打的比例', 'notes': '一次同时打几个键', 'jack': '叠', 'hammer': '叠', 'alt': '一只手在两处之间快打', 'trill': '单手交互',
    'exact': '快而没有黄头的键', 'small': '窄键', 'land': '抬手之后马上要打的键', 'lift': '抬手', 'flickair': '往上划的 FLK', 'start': '长条的头',
    'change': '键种来回换', 'unison': '两手同时打', 'mixed': '两手同时打不同种的键', 'pair': '两手一起快打', 'splash': '旁边有键、容易误触',
    'closing': '旁边没有空位的快键', 'uneven': '两手不轮流的快段', 'shift': '和上一排错开一点的快键', 'column': '纵连', 'broad': '宽键的纵连',
    'gallop': '附点节奏', 'novel': '没有重复过的配置', 'run': '搓和划的次数', 'turn': 'SLIDE 来回拐弯'}
COUNT = {'seconds': '长度', 'CHR': '黄头的比例', 'FLK': 'FLK 的比例', 'width 2': '1～2 格窄键的比例', 'width 14': '全宽键的比例', 'kinds': '键种的多样',
    'keys': '键位的多样', 'lifts': '抬手的次数', 'downs': '下划的次数', 'held': '按着长条的时间', 'held two': '一只手按两条的时间',
    'slide travel': 'SLIDE 移动的距离', 'breadth changes': '前后两排宽窄的变化', 'gap 50': '前后两排的间隔', 'gap 75': '前后两排的间隔',
    'rhythm': '节奏的多样', 'off beat': '不在正拍上的键', 'rest': '休息的时间', 'longest run': '最长的连续段', 'in 1 s': '最密 1 秒的键数',
    'in 3 s': '最密 3 秒的键数', 'in 10 s': '最密 10 秒的键数', 'in 30 s': '最密 30 秒的键数', 'ending': '结尾比全曲密多少', 'tempo': 'BPM',
    'air travel': 'AIR 线移动的距离', 'crush': 'AIR CRUSH 的数量'}


def named(column):
    """What a column of strain.features() counts, in Chinese."""
    if column in COUNT: return COUNT[column]
    if column.startswith('level'): return '各段的强度'
    return CURVE.get(column.rpartition(' ')[0], column)   # '<curve> each' and '<curve> peak'


# ---- the constant ----

class Stale(ValueError):
    """rating.json was trained on other numbers than the code gives now."""
    def __str__(self): return 'rating.json 和现在的 strain.py、patterns.py 对不上，要重新训练（train_rating.py）'


@lru_cache(1)
def table():
    return json.loads(MODEL.read_text(encoding='utf-8'))


def scaled(numbers, model):
    """The numbers of strain.features() as the regression takes them: logarithms, 0 what is ordinary, 1 a standard deviation more."""
    if numbers.keys() != set(model['columns']): raise Stale
    return [max(-LIMIT, min(LIMIT, (math.log(max(numbers[k], 0.0) + add) - mean) / sd))
        for k, add, mean, sd in zip(model['columns'], model['add'], model['mean'], model['sd'])]


def constant(z, model):
    """A bell times a polynomial of the second degree, which far from all charts comes to nothing, and beside it a line over the levels, which goes on."""
    bell = math.exp(-model['width'] * sum(map(mul, z, z)))
    curved = model['one'] + sum(map(mul, model['line'], z)) + sum(v * sum(map(mul, row, z[i:])) for i, (v, row) in enumerate(zip(z, model['square'])))
    return model['base'] + bell * curved + sum(map(mul, model['levels'], z))


def today(about, table):
    """What the game would give a chart now that stands at `about` among all official ones: more below 15, where old charts kept their constants."""
    return about + scores.between(about, table['at'], table['add'])


def unlike(z, about, usual):
    """How far a chart is from the official ones of its level, about 0.9 for one of them; and by which columns: [(standard deviations, column)], the most first."""
    x = min(16.0, max(11.0, about)) - 13.5
    away = [((v - a - b * x - c * x * x) / sd, k) for k, v, (a, b, c), sd in zip(usual['columns'], z, usual['line'], usual['sd'])]
    return math.sqrt(sum(d * d for d, _ in away) / len(away)), sorted(away, key=lambda x: -abs(x[0]))


def interval(about, far, spread):
    """{'80': half its width, '50': ...}: as far as so many percent of the official charts were off that the regression had not seen."""
    error = scores.between(about, spread['levels'], spread['error']) * max(spread['least'], spread['at 0'] + spread['slope'] * min(far, spread['most']))
    return {share: k * error for share, k in spread['times'].items()}


def warnings(about, far, away, usual, seconds=0.0):
    out, about = [], round(about, 1)   # (as it is printed)
    if far > usual['far'] or abs(away[0][0]) > usual['one']:
        most = []
        for d, k in away:
            what = f"{named(k)}{'偏多' if d > 0 else '偏少'}"
            if abs(d) > 0.6 * usual['one'] and what not in most: most.append(what)
        out.append('和同定数的官方谱不像' + (f"（{'，'.join(most[:3])}）" if most else '') + '，估得更不准')
    if seconds > LONG: out.append(f'全曲 {seconds:.0f} 秒，比官方谱都长（最长 {LONG} 秒左右），轻松的段落多就会估低')
    if about < LOWEST: out.append(f'低于 {LOWEST} 的官方谱定数很散，这一带误差大')
    if about >= scores.DECIMALS: out.append(f'{scores.DECIMALS} 以上几乎没有官方谱可以比，不给小数')
    elif about > HIGHEST: out.append(f'高于 {HIGHEST} 的官方谱很少，只能说个大概')
    return out


# ---- a stretch of a chart ----

def piece(points, a, b):
    """What lies from tick a to b of a path: [(tick, places ..., flag)]."""
    def at(t):
        p, q = next((p, q) for p, q in zip(points, points[1:]) if p[0] < q[0] >= t)
        return (t, *(u + (v - u) * (t - p[0]) / (q[0] - p[0]) for u, v in zip(p[1:-1], q[1:-1])), True)
    return [points[0] if points[0][0] >= a else at(a)] + [p for p in points[1:-1] if a < p[0] < b] + [points[-1] if points[-1][0] <= b else at(b)]


def cut(chart, perf, a, b):
    """The chart and its hands from tick a up to b, as if there were no more of it. A long note over the first edge is pressed there;
    one over the last is held up to it, and an AIR on its end is gone."""
    def part(x): return replace(x, points=piece(x.points, a, b), **({'air': ''} if isinstance(x, Long) and x.last > b else {}))
    within = lambda points: points[0][0] < b and points[-1][0] > a
    longs = {id(l): part(l) for l in chart.longs if within(l.points)}
    touches = []
    for x in perf.touches:
        if not x.held:
            if a <= x.tick < b: touches.append(x)
        elif id(x.source) in longs:
            l = longs[id(x.source)]
            held = [(max(a, h[0]), *h[1:]) for h, end in zip(x.held, [h[0] for h in x.held[1:]] + [x.end]) if h[0] < b and end > a]
            _, hand, fingers = held[0]
            touches.append(replace(x, tick=l.tick, end=l.last, cell=l.points[0][1], width=l.points[0][2], hand=hand, fingers=fingers, air=l.air, held=held, source=l))
    now = [v for t, v in chart.bpms if t <= a][-1:] or [chart.bpms[0][1]]
    return (replace(chart, bpms=[(a, now[0])] + [(t, v) for t, v in chart.bpms if a < t < b], longs=list(longs.values()), notes=[n for n in chart.notes if a <= n.tick < b],
            lines=[part(l) for l in chart.lines if within(l.points)], crushes=[z for z in chart.crushes if a <= z.tick < b]),
        replace(perf, touches=sorted(touches, key=lambda x: (x.tick, x.cell)), lifts=[x for x in perf.lifts if a <= x[0] < b], broken=[], tight=[]))


def stretch(chart, perf, seconds=STRETCH):
    """(from tick, up to tick): so many seconds in which the hands go through most."""
    load = levels(costs(chart, perf))   # one a second: what came in up to then
    total = [0.0, *accumulate(math.hypot(a, b) for _, a, b in load)]
    start = load[max(range(len(load) - seconds + 1), key=lambda i: total[i + seconds] - total[i])][0] - 1
    ticks = [t for t in sorted({x.tick for x in perf.touches}) if start < chart.seconds(t) <= start + seconds]
    return ticks[0], ticks[-1] + 1


# ---- a chart ----

def measure(tick): return round(tick / RES, 2)


def rate(chart, perf, model=None):
    """All that is said of a chart (perf: fingers.perform(chart)), JSON-able; measures count from 0."""
    model = model or table()
    numbers = features(chart, perf)
    z = scaled(numbers, model['constant'])
    about = constant(z, model['constant'])
    far, away = unlike(z, about, model['usual'])
    half = interval(about, far, model['spread'])
    now = today(about, model['today'])
    alone = None
    if numbers['seconds'] > LONG:
        a, b = stretch(chart, perf)
        alone = {'seconds': STRETCH, 'from': measure(a), 'to': measure(b), 'constant': today(constant(scaled(features(*cut(chart, perf, a, b)), model['constant']), model['constant']), model['today'])}
    found = find(chart, perf)
    kinds = dimensions(chart, perf, found)
    if kinds.keys() != model['scores']['kinds'].keys(): raise Stale
    marks = scores.score(kinds, about, model['scores'])
    main = worth_naming(found)
    worth = sorted(zip(points(chart, main), main), key=lambda x: -x[0])
    hardest = []
    for a, b, level in places(chart, perf):
        asks = {}
        for p in main:
            both = min(b, p.end) - max(a, p.start)
            if both >= 0: asks[p.kind] = asks.get(p.kind, 0.0) + p.strength * p.count * (both + 1) / (p.end - p.start + 1)
        hardest.append({'from': measure(a), 'to': measure(b), 'level': round(level, 1), 'kinds': sorted(asks, key=lambda k: -asks[k])[:4]})
    raw = slow.burden(chart, perf)
    slows = {'score': slow.score(about, raw), 'places': [{**p, 'from': measure(p['from']), 'to': measure(p['to']),
        'seconds': round(p['seconds'], 1), 'share': round(p['share'], 3)} for p in slow.places(chart, perf)]}
    return {'constant': now, 'among all': about, 'interval': {k: [now - v, now + v] for k, v in half.items()}, 'far': far, 'alone': alone,
        'warnings': warnings(now, far, away, model['usual'], numbers['seconds']),
        'scores': marks, 'axes': scores.axes(marks, model['scores']), 'tags': scores.tags(kinds, about, model['scores']), 'slow': slows, 'hardest': hardest,
        'passages': [{'kind': p.kind, 'from': measure(p.start), 'to': measure(p.end), 'hands': list(p.hands), 'count': p.count,
            'strength': round(p.strength, 2), 'points': round(x, 1)} for x, p in worth[:8]]}


# ---- whether rating.json is of the present code ----

def made_up():
    """No song, but a chart with something of all that is counted, the same in any Python: phrases with rests between, then a jumble."""
    c = Chart(bpms=[(0, 150.0), (10 * RES, 190.0)])
    def row(at, step, width, cells, kind='TAP', air=''): c.notes += [Note(kind, round(at * RES) + k * step, x, width, air=air) for k, x in enumerate(cells)]
    row(1, 24, 4, (0, 8, 4, 12) * 4)                                    # 4K
    row(2.5, 12, 3, range(0, 14, 2), 'FLK')                             # a sweep
    row(3, 12, 4, (4,) * 12, 'FLK')                                     # rubbed in place
    row(4, 24, 6, (5,) * 12)                                            # a column
    row(5, 24, 4, (8, 12) * 8); row(5, 48, 4, (0,) * 8)                 # one hand's trill beside the other
    row(6.5, 96, 4, (0,) * 6, 'FLK', 'AIR'); row(6.5, 96, 4, (4,) * 6, air='ADW')   # 布
    for k in range(6): row(8.5 + k / 4, 1, 4, (12 * (k % 2),), air='AIR'); row(8.5 + k / 4, 48, 4, (12 - 12 * (k % 2), 6))   # Cyaegha
    c.longs.append(Long('SLD', [(11 * RES, 0, 4, True), (11 * RES + 96, 12, 4, True), (12 * RES, 12, 4, True)], ex=True))
    row(11.25, 48, 4, (4, 4, 4, 4))                                     # struck behind a slide that crossed
    row(12.5, 24, 3, (6, 9, 7, 10, 8, 11, 9, 12, 10, 13)); row(12.5, 48, 4, (0,) * 5)   # one hand's trill that drifts
    c.longs.append(Long('SLD', [(14 * RES + 24 * k, 9 * (k % 2), 4, True) for k in range(9)]))   # a slide that shakes
    c.longs += [Long('SLD', [(15 * RES, x, 3, True), (15 * RES + 96, 11 - x, 3, True), (16 * RES, 11 - x, 3, True)]) for x in (1, 10)]   # hands that cross
    row(15.5, 48, 2, (5, 9, 5, 9), 'CHR')
    row(16.5, 12, 3, (0, 2, 4, 6, 8), 'CHR', 'AIR')                     # one lift after another
    t = 17 * RES
    for k in range(240):
        n = k * k * 7 % 101
        w = (1, 2, 2, 3, 4, 4, 4, 8, 16)[n % 9]
        a = min(16 - w, n % 6 + 8 * (k % 2))
        c.notes.append(Note(('TAP', 'TAP', 'CHR', 'TAP', 'FLK')[n % 5], t, a, w, air={3: 'AIR', 7: 'ADW', 9: 'AUL'}.get(n % 13, '')))
        if k % 5 == 0: row(t / RES, 1, 4, (12 - min(12, a),))
        if k % 23 == 0: c.longs.append(Long('SLD', [(t, 4, 3, True), (t + 96, 10, 3, True), (t + 240, 2, 3, True)]))
        if k % 31 == 0: c.longs += [Long('HLD', [(t, x, 3, True), (t + 192, x, 3, True)]) for x in (n % 5, n % 5 + 4)]
        if k % 60 == 0: c.lines.append(Line('TAP', [(t, 4, 4, 5.0, False), (t + 96, 8, 4, 5.0, True)]))
        if k % 90 == 0: c.crushes.append(Crush(t, 0, 4, 5.0, 96, 12, 4, 5.0, interval=24))
        t += 24 if k % 70 > 50 else (12, 16, 24, 24, 24, 24, 48, 96)[n % 8]
    return c.sort()


def counted():
    """What features() and dimensions() make of made_up()."""
    chart = made_up()
    perf = perform(chart)
    return {f.__name__: {k: float(f'{v:.6g}') for k, v in f(chart, perf).items()} for f in (features, dimensions)}


def changed(model):
    """What is counted otherwise than when rating.json was trained, a line each: then its coefficients and tables no longer fit."""
    out, now = [], counted()
    for f, was in model['made up'].items():
        for k in {**was, **now[f]}:
            a, b = was.get(k, math.nan), now[f].get(k, math.nan)
            if not abs(a - b) <= 1e-4 * max(abs(a), abs(b)): out.append(f"{f}() {k} ({KINDS.get(k) if f == 'dimensions' else named(k)}): {a:g}, now {b:g}")
    return out


# ---- in words ----

def wide(text, n):
    """text filled up to n columns of a terminal, where a Chinese character takes two."""
    return text + ' ' * (n - sum(1 + (unicodedata.east_asian_width(c) in 'WF') for c in text))


def names(kinds): return '、'.join(KINDS[k] for k in kinds)


def told(r, model):
    """The lines rate.py prints for a chart."""
    c, alone = scores.shown(r['constant']), r['alone']
    wider, narrower = ('～'.join(map(scores.shown, r['interval'][k])) for k in ('80', '50'))
    out = [f'定数 {c}' + (f'（八成把握 {wider}，五成把握 {narrower}）' if '.' in c else '')]
    if alone: out.append(f"最难的 {alone['seconds']} 秒单独算：{scores.shown(alone['constant'])}（{alone['from']:.0f}～{alone['to']:.0f} 小节）")
    out += [f'注意：{w}' for w in r['warnings']]
    out.append(f"标签：{names(r['tags']) or '没有特别突出的'}")
    out.append(wide('', 18) + wide('分数', 18) + '和同定数的官方谱比')
    for group, kinds in scores.GROUPS.items():
        for i, k in enumerate(kinds):
            s, d = r['scores'][k]['score'], r['scores'][k]['relative']
            n = min(5, round(abs(d) / 10))
            unsure = '?' if model['scores']['kinds'][k]['reliable'] < UNSURE else ''
            out.append(wide(group if i == 0 else '', 5) + wide(KINDS[k] + unsure, 13) + '█' * round(s / 10) + '░' * (10 - round(s / 10)) + f' {s:3.0f}    '
                + ('█' * n if d < 0 else '').rjust(5) + '│' + ('█' * n if d > 0 else '').ljust(5) + f' {d:+.0f}')
    s = r['slow']
    out.append(f"慢速：{s['score']:.0f}（慢速段本身有多难，不和别的谱比；70 以上会打和不会打差很多）" if s['score'] else '慢速：没有要打的慢速段')
    out += [f"  {p['from']:g}～{p['to']:g} 小节，{slow.times(p)}，慢 {p['seconds']:.0f} 秒，{p['keys']} 键" for p in s['places'] if p['share'] >= 0.02]
    out.append('最难的几处（从最难的排起，小节从 0 数起）：')
    out += [f"  {x['from']:g}～{x['to']:g} 小节，强度 {scores.shown(x['level'])}：{names(x['kinds']) or '没有特别的配置'}" for x in r['hardest']]
    return out


def opened(path):
    """The chart in a file, or what is wrong with it."""
    try: chart = load_c2s(path)
    except OSError: return None, '打不开'
    except (ValueError, IndexError): chart = None
    if not chart or not chart.bpms or all(kind == 'AIR' for *_, kind in chart.heads()): return None, '不是谱面，或者没有键'
    return chart, ''


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0], epilog=OFFICIAL)
    ap.add_argument('charts', nargs='+'); ap.add_argument('--json', action='store_true', help='everything rate() says, one line a chart')
    a = ap.parse_args()
    model, said = table(), 0
    for path in a.charts:
        chart, wrong = opened(path)
        if wrong: print(f'{path}：{wrong}', file=sys.stderr); continue
        try: r = rate(chart, perform(chart), model)
        except Stale as e: sys.exit(str(e))
        if a.json: print(json.dumps({'chart': Path(path).name, **r}, ensure_ascii=False))
        else: print('\n' * (said > 0) + Path(path).name, *told(r, model), sep='\n')
        said += 1
    if said and not a.json: print(f'\n{NOTE}\n{scores.MEANS}带 ? 的几项不太准。')
    sys.exit(said < len(a.charts))


if __name__ == '__main__':
    main()
