import json
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'tools'))
import retest
from settings import digest


class Retest(unittest.TestCase):
    def test_duplicate_and_cross_measure(self):
        base = b'TAP\t1\t0\t0\t1\n'
        other = base*2+b'HLD\t2\t300\t5\t1\t700\nFLK\t9\t24\t1\t2\tL\n'
        a, b = retest.changed_ranges(base,other)
        self.assertEqual((a['start'],a['end'],a['tags']),(1,4,{'+TAP':1,'+HLD':1}))
        self.assertEqual(b['tags'],{'+FLK':1})
        self.assertEqual(retest.changed_ranges(base,base.replace(b'\t',b' ')),[])
        self.assertRaises(ValueError, retest.records, b'RESOLUTION\t192\n')

    def test_live_and_mismatched_marks(self):
        old, new = b'TAP\t0\t10\t1\t2\n', b'FLK\t0\t10\t1\t2\tL\n'
        text = f'''[0001 MASTER Example] 专写谱 {digest(old)} 镜像
M2.200 1:20.20 边打边按 该用 SLIDE
[0001 MASTER Example] 自动转谱
M0.200 0:00.80 暂停
[0001 MASTER Example] 专写谱 0000000000000000
M0.200 0:00.80 暂停 </script><script>alert(0)</script>'''
        groups, skip = retest.marks(text)
        self.assertEqual(skip,1)
        tasks = retest.describe('0001_master', old, new, groups['0001_master'])
        self.assertEqual(tasks[0]['marks'][0]['source'],'基准版')
        self.assertTrue(tasks[0]['marks'][0]['mirror'])
        self.assertEqual(tasks[1]['kind'],'核对版本')
        page = retest.html({'tasks':tasks})
        self.assertNotIn('</script><script>alert',page)
        data = json.loads(re.search(r'id="data">(.*?)</script>',page).group(1))
        self.assertEqual(data['tasks'], tasks)

    def test_new_removed_unchanged_and_unique(self):
        raw = b'VERSION\t1\n'
        item = lambda a,b: retest.describe('0001_append', a,b,[])
        self.assertEqual(item(raw,raw),[])
        self.assertEqual(item(raw,None)[0]['kind'],'确认下架')
        self.assertEqual(item(None,raw)[0]['kind'],'整谱新增')
        self.assertNotEqual(item(None,raw)[0]['id'], item(None,raw+b'\n')[0]['id'])
        self.assertEqual(item(raw,raw+b'\n')[0]['kind'],'仅格式或头信息')

    def test_stable_samples_while_retaining_every_change(self):
        rows = [dict(kind='改谱', name='0001_master', start=i, end=i, tags={'+TAP': i+1}, marks=[])
                for i in range(6)]
        rows[0]['marks'] = [{'source': '当前版'}]
        rows.append(dict(kind='改谱', name='0001_easy', start=0, end=10, tags={'+TAP': 8}, marks=[]))
        rows += [dict(kind='改谱', name='0001_master', start=i, end=i, tags={'-MET': 1}, marks=[])
                 for i in range(8)]
        rows += retest.describe('0001_append', None, b'BPM\t0\t0\t120\n', [])
        ident = rows[-1]['id']
        retest.prioritize(rows)
        self.assertEqual([t['firstPass'] for t in rows[:6]], ['标记优先','','居中样本','','','改动最多'])
        self.assertNotEqual(rows[5]['group'], rows[6]['group'])
        self.assertTrue(all(t['firstPass'] for t in rows[6:]))
        self.assertEqual(rows[-1]['id'], ident)
        initial = [(t['group'], t['firstPass']) for t in rows]
        retest.prioritize(rows[::-1])
        self.assertEqual([(t['group'], t['firstPass']) for t in rows], initial)
        self.assertEqual(len(rows), 16)
        self.assertTrue(all('state' not in t for t in rows))

    def test_small_batch_and_unmatched_marks(self):
        rows = retest.describe('0001_hard', b'', b'TAP\t0\t1\t1\t1\nTAP\t3\t1\t1\t1\n',
                               [dict(at=4, version=None, live=False)])
        retest.prioritize(rows)
        self.assertTrue(all(t['firstPass'] and not t['group'] for t in rows))
        self.assertEqual(rows[-1]['firstPass'], '核对版本')
        retest.prioritize([])
