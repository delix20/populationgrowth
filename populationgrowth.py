# Parameters
initial_population = 100
growth_rate = 0.1  # 10.0% growth per time step
time_steps = 20  # number of generations

# Initialize
population = initial_population
populations = [population]  # store population at each step

print("Population Growth Simulation:")
print(f"Starting population: {initial_population}")
print(f"Growth rate: {growth_rate * 100}%\n")

# Simulate growth over time
for t in range(1, time_steps + 1):
    # Formula: Next population = current population × (1 + growth rate)
    population = population * (1 + growth_rate)
    populations.append(population)
    print(f"Generation {t}: {population:.2f}")

print(f"\nFinal population after {time_steps} generations: {population:.2f}")
print(f"Growth factor: {population / initial_population:.2f}x")