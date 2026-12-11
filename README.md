# TFT_Spider 云顶之弈赛季资料工具

把腾讯官方主题站中按赛季发布的**棋子、羁绊、装备和强化符文**整理成可供程序读取的 JSON 和 Python 数据。适合构建赛季资料页、对比版本变化，以及为本地阵容研究准备结构化数据。

采集时分开保留原始响应和处理结果。已记录固定接口的旧赛季可以按版本重建，有历史快照时也可离线转换。图片处理会记录失败链接，避免把下载失败当成完整归档。

## 快速开始

```bash
git clone https://github.com/xiaobing1103/TFT_Spider.git
cd TFT_Spider
python -m pip install -r seasons/s18/requirements.txt
python scripts/tft_spider.py --help
```

可先尝试只生成 S18 文本数据：

```bash
python seasons/s18/main.py --season s18 --skip-images
```

联网采集依赖官方接口仍能返回对应版本。对已保存固定接口的旧赛季，可指定单个赛季重建：

```bash
python scripts/rebuild_historical_seasons.py --season s1
```

结果位于对应赛季的 `tft_data/` 和 `tft_images/`。此仓库发布采集和重建源码，下载生成的游戏图片与历史快照需按对应赛季准备。旧版脚本的离线模式需要原始快照。完整数据和图片准备齐全后，可用 `python scripts/check_all_seasons.py` 检查赛季标识、JSON 结构和图片可读性。

## 数据来源与许可证

数据来自[腾讯官方云顶之弈主题站](https://lol.qq.com/tft/#/champion)。代码沿用 [MIT 许可证](LICENSE)。
