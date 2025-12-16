def define_all_pairs():
    """
    Defines and prints all possible pairs of moves in the Rock-Paper-Scissors game.

    The moves are Rock (R), Paper (P), and Scissors (S).
    A pair represents the move of Player 1 followed by the move of Player 2.
    """
    moves = ['R', 'P', 'S']  # R=Rock, P=Paper, S=Scissors
    all_pairs = []

    # Iterate through all possible moves for Player 1
    for move1 in moves:
        # Iterate through all possible moves for Player 2
        for move2 in moves:
            # Create the pair (Player 1's move, Player 2's move)
            pair = (move1, move2)
            all_pairs.append(pair)

    # Print the results
    print("--- All Possible Rock-Paper-Scissors Pairs (P1's Move, P2's Move) ---")
    print(f"Total number of pairs: {len(all_pairs)}")
    print("Pairs:")
    # Iterate over the pairs and print them in a readable format
    for pair in all_pairs:
        print(f"  {pair}")

    return all_pairs

# Execute the function
if __name__ == "__main__":
    define_all_pairs()