import random
import sys
import time
import matplotlib.pyplot as plt

from lab import (
    iterative_adjacency_dict_dfs,
    iterative_adjacency_matrix_dfs,
    recursive_adjacency_dict_dfs,
    recursive_adjacency_matrix_dfs,
    iterative_adjacency_dict_bfs,
    iterative_adjacency_matrix_bfs,
    adjacency_dict_radius,
    adjacency_matrix_radius,
    adjacency_dict_cycle,
    adjacency_matrix_cycle,
)

# Збільшуємо ліміт рекурсії для великих графів
sys.setrecursionlimit(10000)


def generate_graph(n: int, density: float = 0.2):
    """Генерує випадковий неорієнтований зв'язний граф у двох представленнях."""
    matrix = [[0] * n for _ in range(n)]
    adj_dict = {i: [] for i in range(n)}

    # Гарантуємо зв'язність (остовний ланцюг), щоб radius коректно рахувався
    for i in range(n - 1):
        matrix[i][i + 1] = matrix[i + 1][i] = 1
        adj_dict[i].append(i + 1)
        adj_dict[i + 1].append(i)

    # Додаємо випадкові ребра
    for i in range(n):
        for j in range(i + 2, n):
            if random.random() < density:
                matrix[i][j] = matrix[j][i] = 1
                adj_dict[i].append(j)
                adj_dict[j].append(i)

    for i in range(n):
        adj_dict[i].sort()

    return matrix, adj_dict


def measure_time(func, arg, repeats: int = 5) -> float:
    """Повертає середній час виконання функції у мілісекундах."""
    total = 0.0
    for _ in range(repeats):
        t0 = time.perf_counter()
        func(arg)
        total += (time.perf_counter() - t0) * 1000
    return total / repeats


def run_benchmarks():
    sizes = [20, 50, 100, 200, 300, 450]
    densities = [0.05, 0.5]  # розріджений vs щільний граф

    algorithms = [
        ("Iterative DFS", iterative_adjacency_dict_dfs, iterative_adjacency_matrix_dfs),
        ("Recursive DFS", recursive_adjacency_dict_dfs, recursive_adjacency_matrix_dfs),
        ("Iterative BFS", iterative_adjacency_dict_bfs, iterative_adjacency_matrix_bfs),
        ("Graph Radius", adjacency_dict_radius, adjacency_matrix_radius),
    ]

    fig, axes = plt.subplots(len(algorithms), len(densities), figsize=(12, 14))
    fig.suptitle("Порівняння часу виконання: Словник vs Матриця суміжності", fontsize=14)

    for col, density in enumerate(densities):
        graphs = [generate_graph(n, density) for n in sizes]

        for row, (name, dict_fn, mat_fn) in enumerate(algorithms):
            dict_times = []
            mat_times = []

            for matrix, adj_dict in graphs:
                dict_times.append(measure_time(dict_fn, adj_dict))
                mat_times.append(measure_time(mat_fn, matrix))

            ax = axes[row, col]
            ax.plot(sizes, dict_times, marker="o", label="Словник суміжності (Dict)")
            ax.plot(sizes, mat_times, marker="s", label="Матриця суміжності (Matrix)")
            ax.set_title(f"{name} (щільність p={density})")
            ax.set_xlabel("Кількість вершин (V)")
            ax.set_ylabel("Час (мс)")
            ax.grid(True, linestyle="--", alpha=0.6)
            ax.legend()

    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.savefig("benchmark_results.png", dpi=200)
    plt.show()

    # Окремий тест для пошуку циклів (тільки малі графи через експоненційну складність)
    cycle_sizes = [6, 8, 10, 12, 14]
    c_dict_times, c_mat_times = [], []
    for n in cycle_sizes:
        matrix, adj_dict = generate_graph(n, density=0.45)
        c_dict_times.append(measure_time(adjacency_dict_cycle, adj_dict, repeats=3))
        c_mat_times.append(measure_time(adjacency_matrix_cycle, matrix, repeats=3))

    plt.figure(figsize=(7, 4))
    plt.plot(cycle_sizes, c_dict_times, marker="o", label="Словник суміжності (Dict)")
    plt.plot(cycle_sizes, c_mat_times, marker="s", label="Матриця суміжності (Matrix)")
    plt.title("Пошук циклів (Cycle DFS) на малих графах (p=0.45)")
    plt.xlabel("Кількість вершин (V)")
    plt.ylabel("Час (мс)")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.savefig("benchmark_cycles.png", dpi=200)
    plt.show()


if __name__ == "__main__":
    run_benchmarks()