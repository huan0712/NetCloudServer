import math
import random

from createData import n, m, interference_pairs, iterate_count


# 计算违背的禁止对数量
def calculate_cost(solution, interference_pairs):
    cost = 0
    for (i, j) in interference_pairs:
        if solution[i] == solution[j]:
            cost += 1
    return cost


# 生成一个初始解
def initial_solution(n, m):
    solution = [i % m for i in range(n)]
    random.shuffle(solution)
    return solution


# 生成邻居解
def get_neighbor(solution, m):
    neighbor = solution.copy()
    i = random.randint(0, len(solution) - 1)
    neighbor[i] = random.randint(0, m - 1)
    return neighbor


# 退火算法
def algorithm(n, m, interference_pairs, iterate_count):
    interference_pairs = list(interference_pairs)
    current_solution = initial_solution(n, m)
    current_cost = calculate_cost(current_solution, interference_pairs)
    best_solution = current_solution
    best_cost = current_cost

    temp = 100
    calc_count = 0
    while temp > 0.01:
        for _ in range(iterate_count):

            neighbor = get_neighbor(current_solution, m)
            neighbor_cost = calculate_cost(neighbor, interference_pairs)

            if neighbor_cost < current_cost or random.random() < math.exp((current_cost - neighbor_cost) / temp):
                current_solution = neighbor
                current_cost = neighbor_cost

                if current_cost < best_cost:
                    best_solution = current_solution
                    best_cost = current_cost
                    calc_count = _

        temp *= 0.9

    return best_solution, best_cost, calc_count


# 运行退火算法
best_solution, best_cost, count = algorithm(n, m, interference_pairs, iterate_count)

print("best_solution:", best_solution)
print("best_cost:", best_cost)
print("count:", count)
print("interference_pairs:", interference_pairs)
