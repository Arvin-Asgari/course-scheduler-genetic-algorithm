# Course Scheduler - Genetic Algorithm 📅🧬

**Genetic algorithm optimization** for eliminating professor schedule conflicts. Supports 3 crossover methods over 100K generations to find the perfect conflict-free schedule.

## 📋 Features
- **3 Crossover Methods:** One-point, Two-point, Uniform
- **Smart Mutation:** Constraint-aware mutation ensuring valid time slots
- **Fitness Evaluation:** Minimizes schedule overlaps to zero
- **CSV Integration:** Reads/writes schedule data directly from CSV files
- **100K+ Generations:** Evolves continuously until an optimal solution is found

## 🛠️ Tech Stack
![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![AI](https://img.shields.io/badge/AI-Genetic_Algorithm-green)

## 🚀 Quick Start

**1. Prepare Data**
Create a CSV file with your initial schedule data.
*(Format: Each row = chromosome with time slot assignments)*

**2. Run the Scheduler**
```bash
python scheduler_ga.py
```

**3. Configure Runtime**
- Enter your CSV file path when prompted.
- Choose your crossover method: `one-point`, `two-point`, or `uniform`.

## 🧬 Algorithm Details
- **Population Size:** 10 chromosomes
- **Chromosome Length:** 10 time slots
- **Mutation Rate:** 10%
- **Selection:** Fitness-proportionate (roulette wheel)
- **Goal:** Zero overlaps (fitness score = 0)



[Image of genetic algorithm flowchart]


## 📁 Files
```text
├── scheduler_ga.py        # Main GA implementation
└── example_schedule.csv   # Sample input (not included)
```

## 🎯 Results
The algorithm evolves schedules from **conflicting** → **conflict-free** over multiple generations, outputting the final optimized schedule to a new CSV file.
