import csv
import random

class ScheduleGA:
    def __init__(self, csv_file):
        self.schedule_data = self.read_csv(csv_file)
        self.population_size = 10
        self.chromosome_size = 10
        self.mutation_rate = 0.1
        self.max_generations = 100000
        self.crossover_method = None

    def read_csv(self, csv_file):
        schedule_data = []
        with open(csv_file, 'r') as file:
            reader = csv.reader(file)
            for row in reader:
                chromosome = [int(part) for part in row]
                schedule_data.append(chromosome)
        return schedule_data

    def fitness(self, chromosome):
        fitness_score = 0
        for i in range(self.chromosome_size):
            for j in range(i + 1, self.chromosome_size):
                if chromosome[i] == chromosome[j]:
                    fitness_score -= 1
        return fitness_score

    def crossover(self, parent1, parent2):
        if self.crossover_method == "one-point":
            return self.one_point_crossover(parent1, parent2)
        elif self.crossover_method == "two-point":
            return self.two_point_crossover(parent1, parent2)
        elif self.crossover_method == "uniform":
            return self.uniform_crossover(parent1, parent2)

    def one_point_crossover(self, parent1, parent2):
        crossover_point = random.randint(0, self.chromosome_size - 1)
        child = parent1[:crossover_point] + parent2[crossover_point:]
        return child

    def two_point_crossover(self, parent1, parent2):
        crossover_point1 = random.randint(0, self.chromosome_size - 1)
        crossover_point2 = random.randint(crossover_point1, self.chromosome_size - 1)
        child = (
            parent1[:crossover_point1] +
            parent2[crossover_point1:crossover_point2] +
            parent1[crossover_point2:]
        )
        return child

    def uniform_crossover(self, parent1, parent2):
        child = [
            parent1[i] if random.choice([True, False]) else parent2[i]
            for i in range(self.chromosome_size)
        ]
        return child

    def mutate(self, chromosome):
        for i in range(self.chromosome_size):
            if random.random() < self.mutation_rate:
                mutation_options = self.get_mutation_options(i + 1)
                chromosome[i] = random.choice(mutation_options)

    def get_mutation_options(self, part_number):
        if part_number == 1:
            return [10, 5, 1]
        elif part_number == 2:
            return [5, 15, 10]
        elif part_number == 3:
            return [10, 15, 20]
        elif part_number == 4:
            return [15, 20, 25]
        elif part_number == 5:
            return [2, 20, 25]
        elif part_number == 6:
            return [2, 7, 25]
        elif part_number == 7:
            return [2, 7, 12]
        elif part_number == 8:
            return [7, 12, 17, 22]
        elif part_number == 9:
            return [12, 17, 22]
        elif part_number == 10:
            return [3, 17, 22]

    def select_parent(self, population, fitness_scores):
        total_fitness = sum(fitness_scores)

        if total_fitness == 0:
            # If t=0 select randoms
            return random.choice(population)

        probabilities = [score / total_fitness for score in fitness_scores]
        return random.choices(population, probabilities)[0]

    def run_genetic_algorithm(self):
        current_population = self.schedule_data.copy()
        
        for generation in range(self.max_generations):
            fitness_scores = [self.fitness(chromosome) for chromosome in current_population]
            best_chromosome_index = fitness_scores.index(max(fitness_scores))
            best_chromosome = current_population[best_chromosome_index]

            print(f"Generation {generation + 1}, Best Fitness: {max(fitness_scores)}")

            if max(fitness_scores) == 0:
                print("\nBest Chromosome with 0 overlaps found:")
                print(best_chromosome)
                break  

            new_population = []

            while len(new_population) < self.population_size:
                parent1 = self.select_parent(current_population, fitness_scores)
                parent2 = self.select_parent(current_population, fitness_scores)
                child = self.crossover(parent1, parent2)
                self.mutate(child)
                new_population.append(child)

            current_population = new_population

        if max(fitness_scores) != 0:
            print("\nNo solution with 0 overlaps found within the given generations.")

        # Compare with start
        initial_fitness_scores = [self.fitness(chromosome) for chromosome in self.schedule_data]
        best_initial_fitness = max(initial_fitness_scores)
        print(f"\nBest Initial Fitness: {best_initial_fitness}")

if __name__ == "__main__":
    csv_file_path = input("Enter the path to the CSV file: ")
    schedule_ga = ScheduleGA(csv_file_path)

    crossover_method = input("Choose crossover method (one-point, two-point, uniform): ")
    schedule_ga.crossover_method = crossover_method.lower()

    schedule_ga.run_genetic_algorithm()
