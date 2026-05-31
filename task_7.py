import random
import matplotlib.pyplot as plt


def simulation_of_dice_rolls(num_simulations):
    sum_counts = {i: 0 for i in range(2, 13)}

    for _ in range(num_simulations):
        cube1 = random.randint(1, 6)
        cube2 = random.randint(1, 6)
        result_sum = cube1 + cube2
        sum_counts[result_sum] += 1

    probabilities = {s: count / num_simulations for s, count in sum_counts.items()}

    # Конвертація ймовірностей у відсотки
    probabilities_percent = {s: p * 100 for s, p in probabilities.items()}

    return probabilities_percent


def plot_probabilities(probabilities_percent):
    sums = list(probabilities_percent.keys())
    probs = list(probabilities_percent.values())

    plt.figure(figsize=(10, 6))
    plt.bar(sums, probs, color="#FFB6C1")
    plt.xlabel("Сума")
    plt.ylabel("Ймовірність (%)")
    plt.title("Ймовірності кожної суми при киданні двох кубиків")
    plt.xticks(sums)
    plt.grid(axis="y", linestyle="--", alpha=0.7)
    plt.show()


def main():
    num_simulations = 100000
    probabilities_percent = simulation_of_dice_rolls(num_simulations)

    print("\nЙмовірності кожної суми (у відсотках):")
    for s, p in probabilities_percent.items():
        print(f"Сума {s}: {p:.2f}%")

    plot_probabilities(probabilities_percent)


if __name__ == "__main__":
    main()