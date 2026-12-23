# 这里写出的 c2s

c2s 是纯文本，每行一条记录，字段用制表符分开。`RESOLUTION` 是 384：一个 4/4 小节 384 tick。场地 16 格，从左往右 0～15；键的位置写左边的格子和宽度。

`tools/c2s.py` 只读写下面这些记录，其余（CLK、STP、DCM、点击音等）读的时候忽略。

| 记录 | 内容 |
| --- | --- |
| `BPM` `MET` `SFL` | 变速、拍号、流速（起点、长度、倍率；没写的时间是 1 倍） |
| `SLP` `SLA` | 新版官方谱的流速：`SLP` 比 `SFL` 多一个时间线编号，0 是所有键共用的；`SLA` 指定某一块（起点、位置、宽度、长度）里的键跟哪条时间线走。转谱时不写这两种 |
| `TAP` `CHR` `FLK` | TAP、ExTAP、FLICK |
| `HLD` `HXD` | HOLD；`HXD` 的头是 ExTAP |
| `SLD` `SLC` `SXD` `SXC` | SLIDE 的一段；`C` 结尾的终点是看不见的控制点，`X` 的头是 ExTAP |
| `AIR` `AUL` `AUR` `ADW` `ADL` `ADR` | AIR：上、左上、右上、下、左下、右下 |
| `AHD` `ASD` `ASC` | AIR HOLD、AIR SLIDE；`ASC` 的终点没有 ACTION |
| `ALD` | AIR CRUSH：间隔 0 只画一条彩带，不判定；间隔大于长度时只有起点一块板 |

- **一条 SLIDE 由首尾相接的几段组成**，靠“上一段的终点和下一段的起点时间、位置、宽度都相同”接上。所以两条不同的 SLIDE 不能在同一时间、同一位置首尾相接，`draft.py` 会让前一条提前 6 tick 结束。
- **长度为 0 的记录、超出 16 格的键不能写**，`save_c2s()` 会报错并指出小节。
- **彩带是固定宽度的细线**，和记录里写多宽无关，线在那几格正中：`DEF`（粉红）约半格，其他颜色约四分之一格。不想看到彩带就把颜色写成 `NON`。颜色后面还可以写朝向：`DEF` 平放、`AxisY` 竖着、`AxisZ` 宽度朝前后、`Trace` 细管。

## 小数格：这里的扩展

官方 c2s 的位置和宽度都是整数，画不出平滑的弧线。这里允许**不判定的东西**带小数：`SLC`、`SXC`、`ASC` 的终点（以及从那里接着走的下一段起点），和 `ALD` 的位置、宽度。要按的头、`SLD` 的终点和单独的键仍然必须是整格。

能读的有 [WebSekai](https://chartview.unipjsk.com) 的播放器和 [chuni-chart-rs](https://github.com/watagashi-uni/chuni-chart-rs)。别的 c2s 工具不一定认，要给它们用时先取整。
