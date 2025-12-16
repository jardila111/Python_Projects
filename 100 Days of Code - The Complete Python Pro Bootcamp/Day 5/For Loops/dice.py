import random
import matplotlib.pyplot as plt
from collections import Counter


def dice_roll_simulation(num_rolls):
    """
    Simulates rolling a standard six-sided dice a specified number of times
    and visualizes the results as a histogram.
    """
    # 1. Simulation: Throw the dice
    results = [random.randint(1, 6) for _ in range(num_rolls)]

    # 2. Data Preparation: Count the frequency of each outcome
    # Counter is used to quickly aggregate the number of times each face (1-6) appeared.
    counts = Counter(results)

    # Ensure all possible outcomes (1 through 6) are represented,
    # even if they didn't appear in the rolls, for proper histogram labeling.
    outcomes = sorted(counts.keys())
    frequencies = [counts[i] for i in outcomes]

    # 3. Print Results (Optional)
    print(f"--- Dice Roll Simulation Results ({num_rolls} Rolls) ---")
    for outcome, frequency in zip(outcomes, frequencies):
        print(f"  Face {outcome}: {frequency} times")
    print("-" * 40)

    # 4. Visualization: Plotting the results using Matplotlib

    # Create the figure and axes
    plt.figure(figsize=(10, 6))

    # Create a bar chart (histogram)
    # The 'align' and 'rwidth' parameters make the bars look clean and centered on the integers.
    # The 'bins' are set to the exact face values (1, 2, 3, 4, 5, 6)
    plt.hist(results, bins=range(1, 8), align='left', rwidth=0.8, color='skyblue', edgecolor='black')

    # Label the X-axis with the actual dice faces (integers 1 to 6)
    plt.xticks(range(1, 7))

    # Set titles and labels
    plt.title(f'Distribution of {num_rolls} Dice Rolls', fontsize=16)
    plt.xlabel('Dice Face Value', fontsize=12)
    plt.ylabel('Frequency (Count)', fontsize=12)

    # Add a horizontal line to represent the expected theoretical average
    expected_avg = num_rolls / 6
    plt.axhline(expected_avg, color='red', linestyle='--', linewidth=1,
                label=f'Theoretical Average ({expected_avg:.2f})')

    # Add legend and grid
    plt.legend()
    plt.grid(axis='y', alpha=0.5)

    # Display the plot
    plt.show()


# --- Execution ---
NUM_ROLLS = 1000
dice_roll_simulation(NUM_ROLLS)