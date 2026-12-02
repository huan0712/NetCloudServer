import random
import sys
from createData import n, m, interference_pairs


# 随机生成方法
def random_search(n, m, interference_pairs, max_iter=1000):
    """
    请在该方法下实现随机指配算法

    :param n: 链路数量
    :param m: 频率数量
    :param interference_pairs: 禁止对
    :param max_iter: 最大迭代次数，默认为1000
    :return: 
        best_solution: 最优解列表
        best_cost: 违背的禁止对数量
        count: 迭代次数
    """
    best_solution = []
    best_cost = 0
    count = 0
    
    # 在这里开始编写你的代码

    return best_solution, best_cost, count


# 运行随机生成方法
best_solution, best_cost, count = random_search(n, m, list(interference_pairs), max_iter=1000)

print("best_solution:", best_solution)
print("best_cost:", best_cost)
print("count:", count)
print("interference_pairs:", interference_pairs)
