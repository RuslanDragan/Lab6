import heapq

INF = float('inf')


def Dijkstra_List(graph, s):
    # s - стартова вершина (ключ у словнику)

    # Ініціалізація відстаней: ставимо всім INF
    # graph.keys() повертає всі вершини (1, 2, ..., 8)
    dist = {v: INF for v in graph}
    pred = {v: None for v in graph}

    dist[s] = 0
    pq = [(0, s)]  # Черга з пріоритетом

    while pq:
        current_dist, u = heapq.heappop(pq)

        if current_dist > dist[u]:
            continue

        # Рядок 13 псевдокоду: foreach v in Adjacency List
        # Тут ми проходимося тільки по існуючих сусідах, не перебираючи нулі
        for v, weight in graph[u].items():
            if dist[v] > dist[u] + weight:
                dist[v] = dist[u] + weight
                pred[v] = u
                heapq.heappush(pq, (dist[v], v))

    return pred, dist


def print_path(pred, target, start_node):
    path = []
    curr = target
    while curr is not None:
        path.append(curr)
        if curr == start_node:
            break
        curr = pred[curr]
    return " -> ".join(map(str, path[::-1]))


# --- Вхідні дані: Варіант 11 у вигляді Списку суміжності ---
# Я переписав дані з вашої матриці у словник
# {Звідки: {Куди: Вага, Куди: Вага}}
graph_adj_list = {
    1: {2: 4, 3: 1, 4: 4},
    2: {1: 4, 5: 7, 6: 3},
    3: {1: 1, 4: 5, 6: 5, 8: 4},
    4: {1: 4, 3: 5, 5: 1},
    5: {2: 7, 4: 1, 7: 4},
    6: {2: 3, 3: 5, 7: 6},
    7: {5: 4, 6: 6, 8: 5},
    8: {3: 4, 7: 5}
}

start_node = 1  # Тепер можна писати прямо 1, бо ключі словника - це числа 1-8

pred_result, dist_result = Dijkstra_List(graph_adj_list, start_node)

print(f"{'Вершина':<10} {'Вага':<10} {'Шлях'}")
print("-" * 50)

# Сортуємо вершини для красивого виводу (1, 2, 3...)
for v in sorted(graph_adj_list.keys()):
    if v != start_node:
        path_str = print_path(pred_result, v, start_node)
        print(f"{v:<10} {dist_result[v]:<10} {path_str}")