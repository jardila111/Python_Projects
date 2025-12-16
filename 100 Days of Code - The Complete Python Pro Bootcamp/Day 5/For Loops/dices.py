import random
import matplotlib.pyplot as plt
from collections import Counter


def two_dice_roll_simulation(num_rolls):
    """
    Simulates rolling two standard six-sided dice a specified number of times
    and visualizes the distribution of their sums as a histogram.
    """
    # 1. Simulation: Throw two dices and sum their results
    results_sum = []
    for _ in range(num_rolls):
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        results_sum.append(die1 + die2)

    # 2. Data Preparation: Count the frequency of each possible sum (2 to 12)
    counts = Counter(results_sum)

    # Ensure all possible sums (2 through 12) are represented,
    # even if they didn't appear in the rolls, for proper histogram labeling.
    # The keys() method of Counter returns unique elements as a list.
    outcomes = sorted(counts.keys())

    # Populate frequencies for all possible sums, handling sums that might not have appeared
    all_possible_sums = range(2, 13)  # Sums can range from 1+1=2 to 6+6=12
    frequencies = [counts.get(s, 0) for s in all_possible_sums]

    # 3. Print Results (Optional)
    print(f"--- Two Dice Roll Simulation Results ({num_rolls} Rolls) ---")
    for outcome_sum, frequency in zip(all_possible_sums, frequencies):
        print(f"  Sum {outcome_sum}: {frequency} times")
    print("-" * 40)

    # 4. Visualization: Plotting the results using Matplotlib

    # Create the figure and axes
    plt.figure(figsize=(12, 7))

    # Create a bar chart (histogram)
    # The 'bins' should cover all sums from 2 to 12.
    # 'range(1.5, 13.5)' creates bins like [1.5, 2.5), [2.5, 3.5), ..., [11.5, 12.5)
    # This centers the bars correctly on the integer sum values.
    plt.hist(results_sum, bins=range(2, 14), align='left', rwidth=0.8, color='lightgreen', edgecolor='darkgreen')

    # Label the X-axis with the actual sum values (integers 2 to 12)
    plt.xticks(range(2, 13))

    # Set titles and labels
    plt.title(f'Distribution of Sums from {num_rolls} Two-Dice Rolls', fontsize=16)
    plt.xlabel('Sum of Two Dice', fontsize=12)
    plt.ylabel('Frequency (Count)', fontsize=12)

    # Add grid
    plt.grid(axis='y', alpha=0.5)

    # Display the plot
    plt.show()


# --- Execution ---
NUM_ROLLS = 1000
two_dice_roll_simulation(NUM_ROLLS)