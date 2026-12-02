import random
import numpy as np

from createData import n, m, interference_pairs, iterate_count


# 计算违背的禁止对数量
def calculate_cost(solution, interference_pairs):
    cost = 0
    for (i, j) in interference_pairs:
        if solution[i] == solution[j]:
            cost += 1
    return cost

# 生成一个随机解
def random_solution(n, m):
    return [random.randint(0, m-1) for _ in range(n)]

# 获取邻居解
def get_neighbors(solution, m):
    neighbors = []
    for i in range(len(solution)):
        for f in range(m):
            if solution[i] != f:
                neighbor = solution.copy()
                neighbor[i] = f
                neighbors.append((neighbor, i, f))
    return neighbors

# 禁忌搜索算法
def algorithm(n, m, interference_pairs, iterate_count, tabu_tenure=50):
    current_solution = random_solution(n, m)
    best_solution = current_solution.copy()
    best_cost = calculate_cost(current_solution, interference_pairs)
    tabu_list = np.zeros((n, m))
    count = 0
    for i in range(iterate_count):
        neighbors = get_neighbors(current_solution, m)
        best_neighbor = None
        best_neighbor_cost = float('inf')
        best_move = None

        for neighbor, i, f in neighbors:
            cost = calculate_cost(neighbor, interference_pairs)
            if cost < best_neighbor_cost and tabu_list[i][f] == 0:
                best_neighbor = neighbor
                best_neighbor_cost = cost
                best_move = (i, f)

        if best_neighbor is None:
            break

        current_solution = best_neighbor
        if best_neighbor_cost < best_cost:
            best_solution = best_neighbor
            best_cost = best_neighbor_cost
            count = i

        # 更新禁忌列表
        tabu_list = np.maximum(tabu_list - 1, 0)
        if best_move is not None:
            tabu_list[best_move[0]][best_move[1]] = tabu_tenure

    return best_solution, best_cost, count

# 运行禁忌搜索算法
best_solution, best_cost, count = algorithm(n, m, interference_pairs, iterate_count, tabu_tenure=50)

print("best_solution:", best_solution)
print("best_cost:", best_cost)
print("count:", count)
print("interference_pairs:", interference_pairs)
