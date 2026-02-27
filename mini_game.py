import random, time, os

# ----- Global Data -----
SYMBOLS = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@#$%&*")
LIVES = 3
SCORE = 0
STREAK = 0


def clear():
    os.system('cls')


def generate_grid(size):
    grid = []
    for _ in range(size):
        row = [random.choice(SYMBOLS) for _ in range(size)]
        grid.append(row)
    return grid


def show_grid(grid):
    for row in grid:
        print("  ".join(row))


def ask_question(grid):
    size = len(grid)
    question_type = random.choice(["symbol_at", "position_of", "count_symbol"])

    if question_type == "symbol_at":
        r, c = random.randint(0, size - 1), random.randint(0, size - 1)
        ans = grid[r][c]
        print(f"What symbol was at row {r + 1}, column {c + 1}?")
        user = input("> ").strip().upper()
        return user == ans

    elif question_type == "position_of":
        sym = random.choice(random.choice(grid))
        print(f"At which position was symbol '{sym}'? (format: row col)")
        user = input("> ").strip().split()
        if len(user) != 2: return False
        r, c = int(user[0]) - 1, int(user[1]) - 1
        return 0 <= r < size and 0 <= c < size and grid[r][c] == sym

    elif question_type == "count_symbol":
        sym = random.choice(random.choice(grid))
        actual = sum(row.count(sym) for row in grid)
        print(f"How many times did '{sym}' appear?")
        user = input("> ").strip()
        return user.isdigit() and int(user) == actual


def play_round(level):
    global SCORE, LIVES, STREAK
    size = 3 + level // 2
    grid = generate_grid(size)
    clear()
    print(f"LEVEL {level} | Grid size: {size}x{size}")
    show_grid(grid)
    mem_time = max(3, 6 - level)
    time.sleep(mem_time)
    clear()
    print("Now answer the question:\n")

    correct = ask_question(grid)
    if correct:
        STREAK += 1
        gain = 5 + STREAK
        SCORE += gain
        print(f"✅ Correct! +{gain} points (Streak: {STREAK})")
    else:
        STREAK = 0
        LIVES -= 1
        print(f"❌ Wrong! Lives left: {LIVES}")
    time.sleep(1.5)


def save_highscore(player):
    try:
        with open("highscore.txt", "a") as f:
            f.write(f"{player}: {SCORE}\n")
    except:
        pass


def main():
    global SCORE, LIVES, STREAK
    clear()
    print("=== MEMORY MATRIX ===")
    player = input("Enter your name: ")
    level = 1

    while LIVES > 0:
        play_round(level)
        level += 1
    clear()
    print(f"💀 You lost! Final Score: {SCORE}")
    save_highscore(player)


if __name__ == "__main__":
    main()
