import math
import random
from createData import n, m, interference_pairs, iterate_count


# 退火算法
def algorithm(n, m, interference_pairs, iterate_count):
    """
    模拟退火算法的实现方法

    :param n: 链路数量
    :param m: 频率数量
    :param interference_pairs: 禁止对
    :param iterate_count: 迭代总数
    :return: 
        best_solution: 最优解列表
        best_cost: 违背的禁止对数量
        count: 迭代次数
    """
    best_solution = []
    best_cost = 0
    count = 0

    # 在这里开始编写你的代码

    return best_solution, best_cost, calc_count


# 运行退火算法
best_solution, best_cost, count = algorithm(n, m, interference_pairs, iterate_count)

print("best_solution:", best_solution)
print("best_cost:", best_cost)
print("count:", count)
print("interference_pairs:", interference_pairs)
