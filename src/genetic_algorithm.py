import random

def initialize_population(pop_size, gene_length):
    return [[random.randint(0, 1) for _ in range(gene_length)] for _ in range(pop_size)]

def fitness_function(individual):
    return sum(individual)

def crossover(parent1, parent2):
    point = random.randint(1, len(parent1)-1)
    return parent1[:point] + parent2[point:]

def mutate(individual, rate=0.01):
    for i in range(len(individual)):
        if random.random() < rate:
            individual[i] = 1 - individual[i]
    return individual
