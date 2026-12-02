import random
import sys

from createData import n, m, interference_pairs


# 计算违背的禁止对数量
def calculate_cost(solution, interference_pairs):
    cost = 0
    for (i, j) in interference_pairs:
        if solution[i] == solution[j]:
            cost += 1
    return cost

# 生成一个随机解
def random_solution(n, m):
    return [random.randint(0, m - 1) for _ in range(n)]

# 随机生成方法
def random_search(n, m, interference_pairs, max_iter=1000):
    best_solution = random_solution(n, m)
    best_cost = calculate_cost(best_solution, interference_pairs)
    count = 0;
    for i in range(max_iter):
        current_solution = random_solution(n, m)
        current_cost = calculate_cost(current_solution, interference_pairs)
        
        if current_cost < best_cost:
            best_solution = current_solution
            best_cost = current_cost
            count = i
            
    return best_solution, best_cost, count

# 运行随机生成方法
best_solution, best_cost, count = random_search(n, m, list(interference_pairs), max_iter=1000)

print("best_solution:", best_solution)
print("best_cost:", best_cost)
print("count:", count)
print("interference_pairs:", interference_pairs)
