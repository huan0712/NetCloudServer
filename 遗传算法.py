import random

from createData import n, m, interference_pairs, iterate_count


# 计算适应度（违背的禁止对数量）
def calculate_fitness(solution, interference_pairs):
    fitness = 0
    for (i, j) in interference_pairs:
        if solution[i] == solution[j]:
            fitness += 1
    return fitness

# 生成初始种群
def initial_population(pop_size, n, m):
    population = []
    for _ in range(pop_size):
        solution = [i % m for i in range(n)]
        random.shuffle(solution)
        population.append(solution)
    return population

# 选择
def selection(population, fitnesses, num_parents):
    parents = random.choices(population, weights=fitnesses, k=num_parents)
    return parents

# 交叉
def crossover(parent1, parent2):
    crossover_point = random.randint(0, len(parent1) - 1)
    child1 = parent1[:crossover_point] + parent2[crossover_point:]
    child2 = parent2[:crossover_point] + parent1[crossover_point:]
    return child1, child2

# 变异
def mutation(solution, mutation_rate, m):
    for i in range(len(solution)):
        if random.random() < mutation_rate:
            solution[i] = random.randint(0, m - 1)
    return solution

# 遗传算法
def algorithm(n, m, interference_pairs, iterate_count, pop_size=100, mutation_rate=0.01):
    population = initial_population(pop_size, n, m)
    best_solution = None
    best_fitness = float('inf')
    count = 0
    for generation in range(iterate_count):
        fitnesses = [calculate_fitness(ind, interference_pairs) for ind in population]

        if min(fitnesses) < best_fitness:
            best_fitness = min(fitnesses)
            best_solution = population[fitnesses.index(best_fitness)]
            count = generation

        if best_fitness == 0:
            break

        parents = selection(population, fitnesses, pop_size // 2)
        next_generation = []

        for i in range(0, len(parents), 2):
            parent1 = parents[i]
            parent2 = parents[i + 1] if i + 1 < len(parents) else parents[0]

            child1, child2 = crossover(parent1, parent2)
            next_generation.extend([mutation(child1, mutation_rate, m), mutation(child2, mutation_rate, m)])

        population = next_generation[:pop_size]

    return best_solution, best_fitness, count

# 运行遗传算法
best_solution, best_cost, count = algorithm(n, m, list(interference_pairs), iterate_count, pop_size=100, mutation_rate=0.01)

print("best_solution:", best_solution)
print("best_cost:", best_cost)
print("count:", count)
print("interference_pairs:", interference_pairs)