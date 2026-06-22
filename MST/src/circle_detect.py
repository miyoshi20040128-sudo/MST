# グラフに閉路があるかを検出する関数

def circle_detect(V, E):

    #Tは繋がっている頂点対の集合
    T = []
    for edge in E:
        u = edge[0]
        v = edge[1]
        T.append([u, v])

    parent = {}    
    #Cはcycle
    for v in V:
        parent[v] = v
    
     # x が属するグループの代表を調べる
    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    # x のグループと y のグループを合体する
    def union(x, y):
        root_x = find(x)
        root_y = find(y)

        parent[root_y] = root_x

     # 辺を1本ずつ見る
    for u, v in T:
        # u と v がすでに同じグループなら cycle
        if find(u) == find(v):
            return True

        # 別グループなら合体
        union(u, v)

    # 最後まで cycle が見つからなければ False
    return False
    


    


