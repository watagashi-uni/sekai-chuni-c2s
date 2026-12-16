# 谱面列表

名字是 `<PJSK 歌曲 ID，四位>_<难度>`，脚本在 `songs/` 下。脚本里的小节数按“多几节”一栏错开：有官方中二谱的歌跟官方谱数，方便对照，写在脚本开头的 `start(2)` 里。

每张谱的整谱预览图在[下面](#预览图)。

| 名字 | 歌曲 | 多几节 | 手写的重点 |
| --- | --- | ---: | --- |
| `0120_append` | いかないで | 0 | 长条末尾原地连续上划的 7 段改成 AIR 线，线上挂 AIR CRUSH，其余照自动草稿 |
| `0135_append` | 六兆年と一夜物語 | 0 | 重拍拆成左右手；33 小节双手抬起、落在楼梯第一个键上 |
| `0447_append` | folern | 2 | 照中二 MASTER 的思路把“一边重拍、另一边三连 FLICK”改成 AIR HOLD；单键 Trace 楼梯改成两格 TAP 楼梯；最后的连续小键楼梯改成 4 格宽、每步 2 格；结尾举手 |
| `0448_append` | Sage | 1 | 一手按两条、中指打中间的四段照原样留着，两条在正中时一手一条；单键 1/32 连打改成两手两处；长 SLIDE 改成一条带 8 次 ACTION 的 AIR 线 |
| `0449_append` | MarbleBlue. | 0 | 沿引导线走的 Trace 改成 AIR SLIDE；全宽重拍拆成左右手，一手停在空中、另一手打小键；结尾画 7 条引导线 |
| `0488_append` | メモリア | 0 | 大重拍拆成左右手；变速停住和闪现的地方只留原谱的键 |
| `0503_append` | 超最終鬼畜妹フランドール・Ｓ | 2 | 两手按住两边、拇指打中间的两段照原样留着；连续上划的 Trace 改成一次 AIR 加一排 AIR CRUSH；结尾举起再落下 |
| `0624_append` | チルノのパーフェクトさんすう学園 | 0 | 长条上写字：「Let's Go!」、脸、「ゆっくりしていってね」、「バカ⑨」都用黑色彩带；Trace 拼的 ①②⑨ 改成按住一条宽 HOLD、数字写在上面；50～54 小节叠在一起的五条长条改成一手一条 |
| `0647_append` | SAN値直葬 | 0 | 左右交替的引导线改成单手 AIR SLIDE；空小节一手举着 |
| `0796_master` | ジグソーパズル | 0 | 装饰长条：拼图块接回一条 SLIDE，按住的长条上用黑色彩带画 1、2、3；十字和碎掉的爱心手改 |

## 试打情况

`check.py` 没报不等于打得了，手感只有真机试过才算数。

| 名字 | 情况（2026-12-16） |
| --- | --- |
| `0447_append` `0796_master` | 试过，提过的问题都改了 |
| `0135_append` `0449_append` | 试过，指出的地方已重写，等复试 |
| `0120_append` `0624_append` | 还没试。0624 重点看 50～54 小节和 56、57 小节 |
| `0448_append` | 50、54、58、62 小节的长条已照意见恢复，等复试 |
| `0488_append` `0503_append` `0647_append` | 还没有专门的意见，按其他几张的反馈同步改过。0503 重点看 32～38 小节刚恢复的长条 |

还没定的小事：

- folern 79、95、104 小节一拍 8 个、2 格宽的楼梯照官方谱最常见的写法留着，觉得小就再加宽。
- 关键长条的头要不要写成 ExTAP。
- メモリア 有 36 条短于 0.1 秒的长条，官方谱里这么短的很少，要不要写成 TAP。
- SAN値直葬 第 8 小节有一处 `check.py` 仍报“三条长条加一个键”。
- MarbleBlue. 27、29 小节斜划后面没有引导线，保留了 AIR。

## 预览图

用 [chuni-chart-rs](https://github.com/watagashi-uni/chuni-chart-rs) 画的转换结果，从左往右、从下往上看，绿色的 `#` 是 PJSK 的小节数（从 0 数）。点开看原尺寸。谱面变了，`build.py` 会重画；`charts/versions.json` 记着每张图对应的谱面版本。

### いかないで（0120_append）

[![いかないで](charts/0120_append.webp)](charts/0120_append.webp)

### 六兆年と一夜物語（0135_append）

[![六兆年と一夜物語](charts/0135_append.webp)](charts/0135_append.webp)

### folern（0447_append）

[![folern](charts/0447_append.webp)](charts/0447_append.webp)

### Sage（0448_append）

[![Sage](charts/0448_append.webp)](charts/0448_append.webp)

### MarbleBlue.（0449_append）

[![MarbleBlue.](charts/0449_append.webp)](charts/0449_append.webp)

### メモリア（0488_append）

[![メモリア](charts/0488_append.webp)](charts/0488_append.webp)

### 超最終鬼畜妹フランドール・Ｓ（0503_append）

[![超最終鬼畜妹フランドール・Ｓ](charts/0503_append.webp)](charts/0503_append.webp)

### チルノのパーフェクトさんすう学園（0624_append）

[![チルノのパーフェクトさんすう学園](charts/0624_append.webp)](charts/0624_append.webp)

### SAN値直葬（0647_append）

[![SAN値直葬](charts/0647_append.webp)](charts/0647_append.webp)

### ジグソーパズル（0796_master）

[![ジグソーパズル](charts/0796_master.webp)](charts/0796_master.webp)
