# AGENTS.md

这是公开仓库。开始前先读 [docs/charting.md](docs/charting.md)（转谱规矩）和 [docs/songs.md](docs/songs.md)（每张谱到哪一步）。

## 不能提交的东西

- PJSK 的 `.sus` / JSON、官方 c2s、未对应到同名手改脚本的谱面或草稿。`.gitignore` 和测试会拦，不要用 `git add -f` 绕过。
- `local.json`，以及其中的服务器、路径、桶。文档、注释、提交说明里也不要写这些，示例用 `local.example.json` 里的占位写法。
- 凭据。`publish.py` 不读取也不输出凭据，由 `local.json` 指定的 `client` 自己处理。
- AGPL / GPL 代码。chuni-chart-rs 和 Viewer 的 SUS 渲染器只当外部工具用。

## 改谱流程

1. 收到「标记」清单就用 `python3 tools/marks.py list.txt` 看每个位置附近的键。清单里的时间是谱面时间。
2. 用 `render.py` 把原谱和现在的谱并排画出来，弄清原谱让手做什么。
3. 只有这一处不对，改 `songs/<名字>.py`；是规则不对，改 `tools/draft.py`。不要直接改 c2s。
4. 能自动发现的问题加进 `check.py` 或 `compare.py`，**再用它把其他谱扫一遍**：同样的问题别处多半也有。
5. 新规矩写进 `docs/charting.md`，这张谱的情况写进 `docs/songs.md`。
6. 重新生成并检查。只提交与同名脚本对应的 `charts/<名字>.c2s` 成品。新增谱面在 `docs/songs.md` 第一张表写歌名，运行 `preview.py --write` 生成指向网页预览器的链接。无需提交整谱图。

```sh
python3 tools/build.py                # 只应该有想改的谱和小节在变，加 --diff 看具体记录
python3 tools/preview.py --write
python3 tools/check.py charts/*.c2s
python3 -m unittest discover -s tests
python3 tools/publish.py --dry-run    # 再去掉 --dry-run，发布到测试文件夹
```

7. 用户说“上线”就发布到正式站，无需等待试打或另行确认。核对本次范围和测试站版本后，用 `publish.py --release --dry-run` 预检，再去掉 `--dry-run` 正式发布，回读核对。只发布部分谱面时，两步都加 `--only` 指定本批。推送 Git 只更新公开预览链接所读的谱面。

新增的规则要有测试，谱面在测试里现编（`examples/demo.py` 的 `Score`）。

## 写法

- 脚本注释用英文，写明小节、原谱是什么、改成什么、为什么。文档和提交说明用中文。
- 两条最容易犯的：**不凭空加 AIR CRUSH**，**长条的尾不加 FLK**。减到打得了就停，不要顺手简化。
- 自动检查没报不等于打得了，没有真机试过就如实写“还没试”。
