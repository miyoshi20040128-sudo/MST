# 最小全域木（Kruskal 法）

ランダムな重み付き無向グラフを作り、Kruskal 法で最小全域木を求めます。

## ディレクトリ

コードは `MST/` にあります。

| パス | 内容 |
| --- | --- |
| `MST/main.py` | 入口。総重みと採用した辺を表示する |
| `MST/src/create_graph.py` | ランダムグラフの生成 |
| `MST/src/model.py` | Kruskal 法 |
| `MST/src/circle_detect.py` | 閉路の判定 |
| `MST/config.toml` | 頂点数、辺を張る確率、重みの範囲、乱数シード |

## 実行

標準ライブラリのみで動きます。

```bash
cd MST
python main.py
```

`config.toml` の `n` が頂点数、`edge_prob` が追加で辺を張る確率です。グラフはまず木になるように辺を張り、そのあとランダムに辺を足すので、入力は連結です。
