import random
import time
import os

def generate_grid(size):
    """Generate a grid of random symbols"""
    symbols = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@#$%&"
    return [[random.choice(symbols) for _ in range(size)] for _ in range(size)]

def display_grid(grid):
    """Print the grid nicely"""
    for row in grid:
        print(" ".join(row))

def ask_question(grid):
    """Ask a random type of memory question"""
    size = len(grid)
    question_type = random.choice(["position", "symbol"])

    if question_type == "position":
        # Ask: What was at row X, column Y?
        r = random.randint(0, size - 1)
        c = random.randint(0, size - 1)
        answer = input(f"What symbol was at row {r + 1}, column {c + 1}? ").strip().upper()
        correct = grid[r][c]
        return answer == correct, correct

    elif question_type == "symbol":
        # Ask: At which position was symbol X?
        r = random.randint(0, size - 1)
        c = random.randint(0, size - 1)
        symbol = grid[r][c]
        answer = input(f"At which position was symbol '{symbol}'? (format: row col) ").strip()
        correct = f"{r + 1} {c + 1}"
        return answer == correct, correct

def main():
    print("=== MEMORY MATRIX ===")
    name = input("Enter your name: ")

    level = 1
    lives = 3
    score = 0

    while lives > 0:
        size = 2 + level  # grid grows every level
        grid = generate_grid(size)
        memorize_time = max(2, 4 + level)  # less time as levels increase

        print(f"\nLEVEL {level} | Grid Size: {size}x{size}")
        print(f"Memorize the grid! You have {memorize_time} seconds.\n")
        display_grid(grid)

        time.sleep(memorize_time)
        os.system('cls')  # clear screen (for most terminals)

        correct, correct_answer = ask_question(grid)
        if correct:
            print("✅ Correct!")
            score += 5 + level
            level += 1
        else:
            print(f"❌ Wrong! The correct answer was: {correct_answer}")
            lives -= 1

        print(f"Lives left: {lives} | Score: {score}")
        print("-" * 40)

    print(f"\n💀 Game Over, {name}! Final Score: {score}")

# 👇 Start the game immediately (without using __name__ check)
main()
