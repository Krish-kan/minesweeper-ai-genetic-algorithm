from genetic_algorithm import initialize_population, fitness_function, crossover, mutate

def solve():
    population = initialize_population(20, 64)
    for generation in range(50):
        population = sorted(population, key=fitness_function, reverse=True)
        next_gen = population[:10]
        while len(next_gen) < 20:
            p1, p2 = population[0], population[1]
            child = crossover(p1, p2)
            child = mutate(child)
            next_gen.append(child)
        population = next_gen
    return population[0]
