
import pygame
import random
import sys

pygame.init()

# ---------------- SCREEN ----------------
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mission Shakti 🚀 | Pilot: Sunita Williams")
clock = pygame.time.Clock()

font = pygame.font.SysFont("arial", 22)
big_font = pygame.font.SysFont("arial", 40)

# ---------------- COLORS ----------------
SPACE = (5, 5, 25)
STAR = (200, 200, 200)

# ---------------- ROCKET ----------------
def reset_rocket():
    return WIDTH // 2, HEIGHT - 120, 0, 0

rocket_x, rocket_y, vel_x, vel_y = reset_rocket()

THRUST = 240
FRICTION = 0.985
MAX_SPEED = 360

# ---------------- SCORE & DIFFICULTY ----------------
score = 0
difficulty = 1.0
diff_timer = 0

# ---------------- STARS ----------------
stars = [[random.randint(0, WIDTH), random.randint(0, HEIGHT)] for _ in range(35)]

# ---------------- SOLAR STORM ----------------
storm_active = False
storm_timer = 0
storm_warning = ""
storm_particles = []

# ---------------- OBSTACLES ----------------
obstacles = []

def create_obstacle():
    return {
        "x": random.randint(40, WIDTH - 40),
        "y": random.randint(-600, -50),
        "r": random.randint(18, 26),
        "speed": 2.5 + difficulty * 0.3
    }

def reset_obstacles(count=5):
    return [create_obstacle() for _ in range(count)]

obstacles = reset_obstacles()

# ---------------- EXPLOSION ----------------
explosion_particles = []
exploding = False
explosion_timer = 0

# ---------------- GAME STATE ----------------
mission_failed = False
axis_warning = ""

# ---------------- DRAW ROCKET ----------------
def draw_rocket(x, y):
    pygame.draw.rect(screen, (210, 210, 220), (x-12, y-25, 24, 50), border_radius=6)
    pygame.draw.polygon(screen, (190, 190, 200),
        [(x-12, y-25), (x+12, y-25), (x, y-45)])
    pygame.draw.circle(screen, (80, 160, 255), (x, y-10), 6)
    pygame.draw.circle(screen, (255, 255, 255), (x, y-10), 6, 1)
    pygame.draw.polygon(screen, (255, 200, 0),
        [(x-6, y+25), (x+6, y+25), (x, y+38)])

# ---------------- RESET GAME ----------------
def reset_game():
    global rocket_x, rocket_y, vel_x, vel_y
    global score, difficulty, diff_timer
    global obstacles, mission_failed
    global storm_active, storm_warning, storm_particles
    global exploding, explosion_particles, explosion_timer

    rocket_x, rocket_y, vel_x, vel_y = reset_rocket()
    score = 0
    difficulty = 1.0
    diff_timer = 0
    obstacles = reset_obstacles()
    mission_failed = False
    storm_active = False
    storm_warning = ""
    storm_particles.clear()
    exploding = False
    explosion_particles.clear()
    explosion_timer = 0

# ---------------- CREATE EXPLOSION ----------------
def create_explosion(x, y):
    particles = []
    for _ in range(40):
        particles.append({
            "x": x,
            "y": y,
            "vx": random.uniform(-200, 200),
            "vy": random.uniform(-200, 200),
            "life": random.uniform(0.6, 1.0)
        })
    return particles

# ---------------- GAME LOOP ----------------
running = True
while running:
    dt = clock.tick(60) / 1000
    screen.fill(SPACE)

    # -------- EVENTS --------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if mission_failed and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                reset_game()

    # -------- STARS --------
    for star in stars:
        star[1] += 60 * dt
        if star[1] > HEIGHT:
            star[1] = 0
            star[0] = random.randint(0, WIDTH)
        pygame.draw.circle(screen, STAR, star, 1)

    if not mission_failed and not exploding:

        score += 1
        diff_timer += dt

        if diff_timer >= 30:
            difficulty += 0.2
            diff_timer = 0
            if len(obstacles) < 10:
                obstacles.append(create_obstacle())

        # -------- CONTROLS --------
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            vel_x -= THRUST * dt
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            vel_x += THRUST * dt
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            vel_y -= THRUST * dt
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            vel_y += THRUST * dt * 0.5

        # -------- MOVEMENT --------
        vel_x = max(-MAX_SPEED, min(MAX_SPEED, vel_x))
        vel_y = max(-MAX_SPEED, min(MAX_SPEED, vel_y))
        rocket_x += vel_x * dt
        rocket_y += vel_y * dt
        vel_x *= FRICTION
        vel_y *= FRICTION

        # -------- OBSTACLES --------
        axis_warning = ""
        for obs in obstacles:
            obs["y"] += obs["speed"]
            pygame.draw.circle(screen, (170, 110, 70),
                               (int(obs["x"]), int(obs["y"])), obs["r"])

            if abs(obs["x"] - rocket_x) < 25 and obs["y"] < rocket_y:
                axis_warning = "⚠ Incoming Obstacle! Change your axis"

            if abs(rocket_x - obs["x"]) < obs["r"] and abs(rocket_y - obs["y"]) < obs["r"]:
                exploding = True
                explosion_particles = create_explosion(rocket_x, rocket_y)
                explosion_timer = 1.0

            if obs["y"] > HEIGHT:
                obs.update(create_obstacle())

    # -------- EXPLOSION ANIMATION --------
    if exploding:
        explosion_timer -= dt
        for p in explosion_particles:
            p["x"] += p["vx"] * dt
            p["y"] += p["vy"] * dt
            p["life"] -= dt
            if p["life"] > 0:
                pygame.draw.circle(screen, (255, 150, 0),
                                   (int(p["x"]), int(p["y"])), 3)

        if explosion_timer <= 0:
            exploding = False
            mission_failed = True

    # -------- DRAW ROCKET --------
    if not exploding:
        draw_rocket(int(rocket_x), int(rocket_y))

    # -------- UI --------
    screen.blit(font.render(f"Score: {score}", True, (255,255,255)), (20, 20))

    if axis_warning:
        screen.blit(font.render(axis_warning, True, (255,180,0)),
                    (WIDTH//2 - 230, 80))

    if mission_failed:
        screen.blit(big_font.render("MISSION ABORTED", True, (255,80,80)),
                    (WIDTH//2 - 170, HEIGHT//2 - 30))
        screen.blit(font.render("Press R to Restart Mission", True, (220,220,220)),
                    (WIDTH//2 - 160, HEIGHT//2 + 15))

    pygame.display.flip()

pygame.quit()
sys.exit()

