#Kruskal法
from src.circle_detect import circle_detect

def model(V, E):

    #重みを小さい順に並べたリストW
    K = 0
    E_sort = sorted(E, key = lambda x:x[-1])

    sorted_pair = [tuple(E_sort[i][:2]) for i in range(len(E_sort))]


    V_prime, E_prime = [], []
    for u, v, w in E_sort:
        E_prime.append([u, v, w])

        # cycle ができたら、その辺を取り消す
        if circle_detect(V, E_prime):
            E_prime.pop()
            continue

        # cycle ができなかったら重みを足す
        K += w

        # MSTの辺数は |V|-1 本
        if len(E_prime) == len(V) - 1:
            break

    return K, E_prime

        





