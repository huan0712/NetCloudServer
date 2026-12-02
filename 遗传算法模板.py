import random
from createData import n, m, interference_pairs, iterate_count


# 遗传算法
def algorithm(n, m, interference_pairs, iterate_count, pop_size=100, mutation_rate=0.01):
        """
    请在该方法下实现禁忌搜索算法

    :param n: 链路数量
    :param m: 频率数量
    :param interference_pairs: 禁止对
    :param iterate_count: 迭代总数
    :param pop_size: 种群规模，默认为100
    :param mutation_rate: 变异概率，默认为0.01
    :return: 
        best_solution: 最优解列表
        best_fitness: 违背的禁止对数量
        count: 迭代次数
    """
    best_solution = []
    best_fitness = 0
    count = 0
    
    # 在这里开始编写你的代码

    return best_solution, best_fitness, count

# 运行遗传算法
best_solution, best_cost, count = algorithm(n, m, list(interference_pairs), iterate_count, pop_size=100, mutation_rate=0.01)

print("best_solution:", best_solution)
print("best_cost:", best_cost)
print("count:", count)
print("interference_pairs:", interference_pairs)