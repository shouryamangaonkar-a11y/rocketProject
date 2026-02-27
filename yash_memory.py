import random
import time
import os

def clear_screen():
    """Clears the screen safely for both terminal and IDLE."""
    # Works on most systems (Windows, Mac, Linux)
    os.system('cls' if os.name == 'nt' else 'clear')
    
def main():
    print("=== MEMORY MATRIX ===")
    name = input("Enter your name: ")

    level = 1
    lives = 3
    score = 0

    while lives > 0:
        size = 2 + level  # grid size increases each level
        grid = [[random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@#$%&")
                 for _ in range(size)] for _ in range(size)]

        print(f"\nLEVEL {level} | Memorize the {size}x{size} grid (You have {(5+1.5*level)} seconds!)\n")
        for row in grid:
            print(" ".join(row))

        time.sleep(5+ 1.5 * level)  # Wait for memorization time
        clear_screen()

        # Ask a random position
        r = random.randint(0, size - 1)
        c = random.randint(0, size - 1)
        answer = input(f"What symbol was at row {r + 1}, column {c + 1}? ").strip().upper()

        if answer == grid[r][c]:
            print("✅ Correct!")
            score += 5
            level += 1
        else:
            print(f"❌ Wrong! The correct answer was {grid[r][c]}")
            lives -= 1

        print(f"Lives left: {lives} | Score: {score}")
        print("-" * 40)

    time.sleep(2)
    print(f"\n🎮 Game Over, {name}! Final Score: {score}")
    input("\nPress Enter to exit...")

# Run the game
main()
