# sekai-chuni-c2s

把 Project SEKAI（PJSK）谱面转成中二节奏 c2s 谱面的工具和规矩，以及一批歌曲的手写修改。

自动转换先出草稿，再由人逐首改成两只手打得了、也好打的谱面。成品用在 [WebSekai 在线谱面预览](https://chartview.unipjsk.com) 的「中二忠实」模式里。

![チルノのパーフェクトさんすう学園 APPEND 转换结果的一段](docs/showcase.webp)

*图中是チルノのパーフェクトさんすう学園 APPEND 的第 48～73 小节，每列两小节。在[谱面列表](docs/songs.md)点击歌名即可预览整谱。*

## 典型对照

每张图左边是 PJSK 原谱，右边是转换结果，两边时间对齐。

| 抬手后沿 AIR 线落键 | 连续上划，AIR 线挂 AIR CRUSH | 按住两条长条打主旋律 |
| --- | --- | --- |
| ![folern 65～66 小节](docs/examples/air-hold.webp) | ![いかないで 20～21 小节](docs/examples/air-crush.webp) | ![Sage 49～50 小节](docs/examples/one-hand.webp) |
| **folern**。一边上划后保持抬手，沿线降到这一侧的下一个键，落键上不叠粉色横条。另一只手打中间的小键。 | **いかないで**。长条尾上划，后面每次上划在线上挂一块板。另一只手跟着 SLIDE 走。弧线靠近时，板收一格让开。 | **Sage**。左手摊开盖住左半边，两侧手指各按一条，中指打中间。右手打重拍。看着像要三只手，其实不用，一个都不删。 |

| Trace 拼的字：写在 HOLD 上 | 小键大滑：首尾相接，不重叠 | 装饰长条：能按的按，其余画出来 |
| --- | --- | --- |
| ![さんすう学園 56～57 小节](docs/examples/drawing.webp) | ![folern 112 小节](docs/examples/small-keys.webp) | ![ジグソーパズル 34 小节](docs/examples/heart.webp) |
| **さんすう学園**。①②⑨ 原本是一大片 Trace，改成按住一条宽 HOLD，字用黑色彩带画在上面。 | **folern**。原谱前后两个键正好相接、一格不叠，转过来也一样。叠上一格就等于送判定保护，难度就变了。 | **ジグソーパズル**。横过去的那一笔和爱心的裂缝只画不判；爱心一手半边。 |

原谱由 [Uni-PJSK-Viewer-Frontend](https://github.com/watagashi-uni/Uni-PJSK-Viewer-Frontend) 的 SUS 渲染器绘制，转换结果由 [chuni-chart-rs](https://github.com/watagashi-uni/chuni-chart-rs) 渲染。每种改法的理由见[转谱规矩](docs/charting.md)。

## 仓库里有什么

```text
tools/      转换、修改、检查、对照、出图、发布的脚本
songs/      每首歌一份，写明在草稿上改了哪里、为什么
charts/     手改脚本生成的 c2s，网页预览直接读取这里的文件
docs/       转谱规矩、c2s 写法、谱面列表
examples/   自制的示例谱和对应的修改脚本
tests/      单元测试，只用自制谱面
```

- [转谱规矩](docs/charting.md)：什么时候写 AIR 线、AIR CRUSH 为什么默认不加、哪些配置要改。想写中二谱的人可以只看这一篇。
- [c2s 写法](docs/format.md)：用到的记录，和这里的小数格扩展。
- [估定数、看手法](docs/rating.md)：估中二定数、给配置打分、画手法图，怎么算的、有多准。
- [谱面列表](docs/songs.md)：按歌曲 ID 查谱、点歌名在线预览、查看手改和试打记录。

[在线预览器](https://chuni-chart-rs.pages.dev/)可以直接打开 GitHub 上的 C2S 或本地文件。仓库只收录与修改脚本对应的转换成品。PJSK 原谱和官方中二谱不提交，重新生成时需要自己准备 PJSK 的 `.sus`。

## 使用

需要 Python 3.10 以上。出图要 Pillow，发布要 brotli：

```sh
pip install -r requirements.txt
```

先用示例谱试一遍，不需要任何游戏文件：

```sh
python3 examples/demo.py demo.json
python3 tools/draft.py demo.json demo.c2s                 # 自动草稿
PYTHONPATH=tools python3 examples/demo_song.py demo.json demo.c2s   # 草稿加手工修改
python3 tools/check.py demo.c2s                           # 找可疑的地方
python3 tools/hands.py demo.c2s --trace 1 1.75            # 看这段怎么分左右手
python3 tools/render.py demo.png demo.json demo.c2s       # 并排画图
```

### 准备 PJSK 谱面

工具读的是 [Sekai-SUS-Parser](https://github.com/watagashi-uni/Sekai-SUS-Parser) 转出的 JSON。编译一次它的 C++ 版：

```sh
git clone https://github.com/watagashi-uni/Sekai-SUS-Parser.git .cache/sus-parser
cd .cache/sus-parser/SusToJsonCpp
g++ -std=c++17 -O1 -I include src/main.cpp src/SusToJson.cpp -o ../../sus_to_json
```

然后把 `.sus` 放成 `.cache/scores/<ID>_<难度>.sus`，例如 `0447_append.sus`。

### 生成和修改

```sh
python3 tools/build.py                       # 全部重新生成到 charts/
python3 tools/build.py --diff 0447_append    # 只生成一张，并列出变了哪些记录
python3 tools/check.py charts/*.c2s
python3 tools/compare.py .cache/scores/0447_append.json charts/0447_append.c2s    # 漏掉的键、松开的长条、凭空加的板
python3 tools/hands.py charts/*.c2s                    # 用两只手打一遍，列出打不了和很紧的地方
python3 tools/show.py charts/0447_append.c2s --from 64 --to 66      # 一行一个时刻，列出键位和按着的长条
python3 tools/render.py out.png --from 60 --to 68 --cell 9 .cache/scores/0447_append.json charts/0447_append.c2s
```

加一首新歌：

1. `python3 tools/build.py <ID>_<难度>`，没有脚本时只准备好 JSON。
2. 用 `draft.py` 出草稿，用 `render.py` 和原谱并排从头看到尾。
3. 照 `songs/` 里现有的写一份 `songs/<ID>_<难度>.py`。常用动作在 `tools/edit.py`，找不到指定的键会直接报错。
4. 再运行 `build.py`，按 [规矩里的检查](docs/charting.md#9-检查) 过一遍，最后在 [谱面列表](docs/songs.md) 的第一张表里加一行，歌名先写纯文字。
5. 运行 `python3 tools/preview.py --write` 给歌名加上预览链接，把脚本、对应的 `charts/<ID>_<难度>.c2s` 和列表一起提交。

不要直接改 `charts/` 里的 c2s，下次生成会丢。

密集的 Trace 要对照原谱看手怎么走。能一口气横划的，用 `e.swipe()` 把草稿里的短 SLIDE 改回同向 FLK。需要按住的，保存时会按原拍修整滑条两边。可见节点要排在整格上，步速变化时可用 `e.glide()` 补隐藏控制点。具体例子见[转谱规矩](docs/charting.md)第 2 节。

### 双手手法分析

[`tools/hands.py`](tools/hands.py) 从头到尾模拟两只手怎么打。每一步都尝试把键分给左右手，考虑手指能跨多远、哪只手正在按长条、能否由另一只手接住长条再抬手。遇到 `check.py` 提示要三只手的位置，可以用它查看具体分工。

```sh
python3 tools/hands.py --quiet charts/*.c2s               # 每张谱只列一行统计
python3 tools/hands.py charts/0447_append.c2s              # 列出问题的小节和原因
python3 tools/hands.py charts/0447_append.c2s --trace 64 66
```

输出是文本。上面的示例谱会得到 `demo.c2s: 0 not playable, 0 tight, 0 brushed`。看每项前面的数量，脚本正常退出也可能有提示。

| 提示 | 含义 | 复查方法 |
| --- | --- | --- |
| `not playable` | 保留下来的分手方案都违反了手法限制 | 往前看一拍，检查抬手后是否马上要落键，长条有没有手接 |
| `tight` | 找到了打法，但有一次移动接近速度上限 | 看能否提前换手，让空手接下一键 |
| `brushed` | 滑动中的长条提前扫过普通键或条头，可能出早 ATTACK | 对照原谱确认位置，必要时把受影响的头改成 ExTAP |

`--trace` 的两个参数是从 0 开始的小节数，可以带小数。它仍然分析整张谱，只展开指定范围的过程。比如示例谱里的 `1.000 L:0-8 R:8-16` 表示第 1 小节开头左手打左半边，右手打右半边。`||` 后面是两只手的状态，`up` 表示抬手，`holds [2, 4]` 表示从第 2 格起按住 4 格，格号从 0 开始。

工具只保留一部分候选打法。遇到 `tight` 可以用同一套限制再多找几种分法，例如把每一步保留的方案从默认的 24 个增到 32 个。

```sh
PYTHONPATH=tools python3 - <<'PY'
from c2s import load_c2s
from hands import play, rubbed

chart = load_c2s('charts/0101_append.c2s')
broken, tight = play(chart, beam=32, trace=(76.8, 77.3))
print(len(broken), 'not playable,', len(tight), 'tight,', len(rubbed(chart)), 'brushed')
PY
```

手法分析不判断变速时能否看清下一键，也不会发现所有多余的重按。还要对照原谱和[整谱预览](docs/songs.md)，按[检查步骤](docs/charting.md#9-检查)回放、试打。

### 估定数和手法图

输入一张 c2s，估它在中二里大概多少定数、有哪些配置、难在哪几段，并画出哪只手、哪根手指按哪个键：

```sh
python3 tools/rate.py charts/0448_append.c2s
python3 tools/play.py out.png charts/0448_append.c2s --hardest
python3 tools/card.py out.png charts/0448_append.c2s        # 一张图：难在哪、难在什么时候
```

怎么算的、有多准，见[估定数、看手法](docs/rating.md)。

### 其他工具

改谱后用 `python3 tools/retest.py --base HEAD~1` 生成[离线试打清单](docs/retest.md)，可合并测试站的标记、记录实机结论并导出待改项。

- `stats.py`：统计一批 c2s 的写法，也可以看某张谱处在什么位置。
- `marks.py`：读取网页播放器「标记」按钮复制出来的清单，列出每个位置附近的键。
- `constants.py`：算出全部谱面的定数，发布时一起带上。
- `publish.py`：把 `charts/` 和定数发布到 S3 兼容的桶，先测试文件夹、再正式文件夹。地址写在 `local.json`（照 `local.example.json` 填，不提交）。

### 在线预览

点击[谱面列表](docs/songs.md)里的歌名即可打开对应的整谱，例如[チルノのパーフェクトさんすう学園 APPEND 第 48 小节](https://chuni-chart-rs.pages.dev/?url=https://raw.githubusercontent.com/watagashi-uni/sekai-chuni-c2s/main/charts/0624_append.c2s&m=48)。预览器从 GitHub 读取当前 `main` 的 C2S，由 [chuni-chart-rs 的 WebAssembly 版](https://github.com/watagashi-uni/chuni-chart-rs/tree/web-preview/web) 在浏览器里绘图。推送到 GitHub 后就能预览，游戏站的正式发布仍由 `publish.py` 单独控制。

[打开预览器](https://chuni-chart-rs.pages.dev/)后可以粘贴 GitHub 文件页或允许跨域读取的 HTTPS 地址，也可以拖入本地 C2S。切换判定范围、跳到指定小节后可复制链接。需要整张图时点「保存整谱」下载 PNG。

本页的几张示意图用 `PYTHONPATH=tools python3 examples/pictures.py` 重画。需要在 `.cache/chuni-chart-rs` 放置 [Rust 渲染器](https://github.com/watagashi-uni/chuni-chart-rs)，另外需要 Node.js 和装好依赖的 Uni-PJSK-Viewer-Frontend（位置写在 `local.json` 的 `viewer`）。

## 测试

```sh
python3 -m unittest discover -s tests
```

## 许可与声明

代码、修改脚本和文档使用 [MIT 许可证](LICENSE)。

本项目是爱好者作品，与 SEGA、Colorful Palette、Crypton Future Media 等权利方无关，也没有得到它们的认可。歌曲、谱面和名称的权利归各自的权利方所有，MIT 许可证不涉及这些内容。请不要在 Issue 或 PR 里上传官方谱面、音频或其他游戏文件。
