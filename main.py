import pygame, sys, random

pygame.init()
CELL = 20
COLS, ROWS = 30, 25
W, H = COLS * CELL, ROWS * CELL
screen = pygame.display.set_mode((W, H + 40))
pygame.display.set_caption("Snake")
clock = pygame.time.Clock()
font = pygame.font.SysFont("couriernew", 22, bold=True)

BG      = (15, 20, 15)
GREEN1  = (50, 200, 80)
GREEN2  = (40, 160, 60)
RED     = (220, 60, 60)
WHITE   = (240, 240, 240)
GRAY    = (60, 60, 60)

def random_food(snake):
    while True:
        pos = (random.randint(0, COLS-1), random.randint(0, ROWS-1))
        if pos not in snake:
            return pos

def reset():
    snake = [(COLS//2, ROWS//2)]
    return {
        "snake": snake,
        "dir": (1, 0),
        "next_dir": (1, 0),
        "food": random_food(snake),
        "score": 0,
        "state": "wait",
        "frame": 0
    }

g = reset()
SPEED = 8

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(); sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP    and g["dir"] != (0, 1):  g["next_dir"] = (0, -1)
            if event.key == pygame.K_DOWN  and g["dir"] != (0,-1):  g["next_dir"] = (0,  1)
            if event.key == pygame.K_LEFT  and g["dir"] != (1, 0):  g["next_dir"] = (-1, 0)
            if event.key == pygame.K_RIGHT and g["dir"] != (-1,0):  g["next_dir"] = (1,  0)
            if event.key == pygame.K_SPACE:
                if g["state"] == "wait":   g["state"] = "play"
                elif g["state"] == "dead": g = reset(); g["state"] = "play"

    if g["state"] == "play":
        g["frame"] += 1
        if g["frame"] % (60 // SPEED) == 0:
            g["dir"] = g["next_dir"]
            hx, hy = g["snake"][0]
            dx, dy = g["dir"]
            new_head = (hx + dx, hy + dy)

            if (new_head[0] < 0 or new_head[0] >= COLS or
                new_head[1] < 0 or new_head[1] >= ROWS or
                new_head in g["snake"]):
                g["state"] = "dead"
            else:
                g["snake"].insert(0, new_head)
                if new_head == g["food"]:
                    g["score"] += 10
                    g["food"] = random_food(g["snake"])
                else:
                    g["snake"].pop()

    screen.fill(BG)

    for x in range(COLS):
        for y in range(ROWS):
            pygame.draw.rect(screen, GRAY, (x*CELL, y*CELL, CELL, CELL), 1)

    fx, fy = g["food"]
    pygame.draw.circle(screen, RED, (fx*CELL + CELL//2, fy*CELL + CELL//2), CELL//2 - 2)

    for i, (sx, sy) in enumerate(g["snake"]):
        color = GREEN1 if i == 0 else GREEN2
        pygame.draw.rect(screen, color, (sx*CELL+1, sy*CELL+1, CELL-2, CELL-2), border_radius=4)

    pygame.draw.rect(screen, (20, 30, 20), (0, H, W, 40))
    score_txt = font.render(f"Score: {g['score']}", True, WHITE)
    screen.blit(score_txt, (10, H + 8))

    if g["state"] == "wait":
        s = pygame.Surface((W, H), pygame.SRCALPHA)
        s.fill((0, 0, 0, 140))
        screen.blit(s, (0, 0))
        t = font.render("SNAKE  -  Press SPACE", True, GREEN1)
        screen.blit(t, t.get_rect(center=(W//2, H//2)))
    elif g["state"] == "dead":
        s = pygame.Surface((W, H), pygame.SRCALPHA)
        s.fill((0, 0, 0, 160))
        screen.blit(s, (0, 0))
        t = font.render(f"GAME OVER  Score: {g['score']}", True, RED)
        screen.blit(t, t.get_rect(center=(W//2, H//2 - 20)))
        t2 = font.render("Press SPACE to restart", True, WHITE)
        screen.blit(t2, t2.get_rect(center=(W//2, H//2 + 20)))

    pygame.display.flip()
    clock.tick(60)
