import random
import time

def main():
    print("=== MEMORY MATRIX ===")
    name = input("Enter your name: ")

    level = 1
    lives = 3
    score = 0

    while lives > 0:
        size = 2 + level  # grid size increases each level
        grid = [[random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@#$%&") for _ in range(size)] for _ in range(size)]

        print(f"\nLEVEL {level} | Memorize the {size}x{size} grid (You have {max(2, 6 - level)} seconds!)\n")
        for row in grid:
            print(" ".join(row))
        time.sleep(max(2, 4 + level))  # wait a few seconds
        print("\033c", end="")  # clear screen (works on most terminals)

        # Ask a random question
        r = random.randint(0, size - 1)
        c = random.randint(0, size - 1)
        answer = input(f"What symbol was at row {r + 1}, column {c + 1}? ").strip().upper()

        if answer == grid[r][c]:
            print("✅ Correct!")
            score += 5 + level
            level += 1
        else:
            print(f"❌ Wrong! The correct answer was {grid[r][c]}")
            lives -= 1

        print(f"Lives left: {lives} | Score: {score}")
        print("-" * 40)

    print(f"\nGame Over, {name}! Final Score: {score}")

# 👇 Just call the main() function directly
main()
