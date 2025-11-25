import math

# Визначаємо нескінченність
INF = float('inf')


def Floyd(W):
    # Визначаємо розмірність матриці (n)
    n = len(W)


    D = [row[:] for row in W]

    # Основні цикли алгоритму
    # for k <- 1 to n do (у Python індексація з 0, тому range(n))
    for k in range(n):
        # for i <- 1 to n do
        for i in range(n):
            # for j <- 1 to n do
            for j in range(n):

                # D[i,j] <- min(D[i,j], D[i,k] + D[k,j])
                # Перевірка, щоб не додавати нескінченності (технічний момент)
                if D[i][k] != INF and D[k][j] != INF:
                    D[i][j] = min(D[i][j], D[i][k] + D[k][j])

    # return D
    return D


# --- Вхідні дані (Варіант 11) ---
# Матриця суміжності 8x8
graph_matrix = [
    [0, 4, 1, 4, INF, INF, INF, INF],  # 1
    [4, 0, INF, INF, 7, 3, INF, INF],  # 2
    [1, INF, 0, 5, INF, 5, INF, 4],  # 3
    [4, INF, 5, 0, 1, INF, INF, INF],  # 4
    [INF, 7, INF, 1, 0, INF, 4, INF],  # 5
    [INF, 3, 5, INF, INF, 0, 6, INF],  # 6
    [INF, INF, INF, INF, 4, 6, 0, 5],  # 7
    [INF, INF, 4, INF, INF, INF, 5, 0]  # 8
]

# Запуск алгоритму
final_matrix = Floyd(graph_matrix)

# --- Вивід результатів ---
print("Результат виконання алгоритму Флойда (Варіант 11):")
print("-" * 60)

# Друк заголовка
headers = [str(i + 1) for i in range(len(final_matrix))]
print("   " + "".join(f"{h:>6}" for h in headers))
print("-" * 60)

# Друк рядків матриці
for i, row in enumerate(final_matrix):
    # Форматування: якщо число ціле - друкуємо як int, інакше як є
    formatted_row = []
    for val in row:
        if val == INF:
            formatted_row.append("INF")
        else:
            formatted_row.append(str(val))

    row_str = "".join(f"{val:>6}" for val in formatted_row)
    print(f"{i + 1} |{row_str}")