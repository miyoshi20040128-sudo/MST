import random

def generate_random_graph(n, edge_prob, weight_min, weight_max, seed):
    """
    n: 頂点数
    edge_prob: 辺を張る確率
    weight_min, weight_max: 辺の重みの範囲
    seed: 乱数固定用
    """

    if seed is not None:
        random.seed(seed)

    # 頂点集合 V = {0, 1, ..., n-1}
    V = list(range(n))

    # 辺集合 E
    E = []

    # まず連結にするために、木っぽく辺を張る
    for i in range(1, n):
        j = random.randint(0, i - 1)
        w = random.randint(weight_min, weight_max)
        E.append([i, j, w])

    # 追加でランダムに辺を張る
    for i in range(n):
        for j in range(i + 1, n):
            # すでに辺がある場合はスキップ
            if any((a == i and b == j) or (a == j and b == i) for a, b, _ in E):
                continue

            if random.random() < edge_prob:
                w = random.randint(weight_min, weight_max)
                E.append([i, j, w])

    return V, E


V, E = generate_random_graph(n=6, edge_prob=0.4,weight_min=1, weight_max=20,seed=0)

print("V =", V)
print("E =", E)