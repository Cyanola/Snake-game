import pygame
import random
import sys


pygame.init()


WIDTH, HEIGHT = 600, 400
CELL = 20
FPS = 5

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 150, 0)
RED = (200, 0, 0)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Змейка")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)


def random_food(snake):
    """Случайная позиция еды, не совпадающая со змейкой."""
    while True:
        x = random.randrange(0, WIDTH, CELL)
        y = random.randrange(0, HEIGHT, CELL)
        if (x, y) not in snake:
            return (x, y)


def draw_grid():
    for x in range(0, WIDTH, CELL):
        pygame.draw.line(screen, (230, 230, 230), (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL):
        pygame.draw.line(screen, (230, 230, 230), (0, y), (WIDTH, y))


def game_over(score):
    screen.fill(BLACK)
    text1 = font.render("Игра окончена!", True, WHITE)
    text2 = font.render(f"Ваш счёт: {score}", True, WHITE)
    text3 = font.render("Нажмите R для рестарта или Esc для выхода", True, WHITE)
    screen.blit(text1, (WIDTH // 2 - text1.get_width() // 2, HEIGHT // 2 - 60))
    screen.blit(text2, (WIDTH // 2 - text2.get_width() // 2, HEIGHT // 2 - 20))
    screen.blit(text3, (WIDTH // 2 - text3.get_width() // 2, HEIGHT // 2 + 20))
    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return True
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()


def main():
    while True:
        snake = [(WIDTH // 2, HEIGHT // 2)]
        direction = (CELL, 0)
        next_direction = direction
        food = random_food(snake)
        score = 0
        running = True

        while running:
            clock.tick(FPS)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP and direction != (0, CELL):
                        next_direction = (0, -CELL)
                    elif event.key == pygame.K_DOWN and direction != (0, -CELL):
                        next_direction = (0, CELL)
                    elif event.key == pygame.K_LEFT and direction != (CELL, 0):
                        next_direction = (-CELL, 0)
                    elif event.key == pygame.K_RIGHT and direction != (-CELL, 0):
                        next_direction = (CELL, 0)

            direction = next_direction
            head = (snake[0][0] + direction[0], snake[0][1] + direction[1])

       
            if head[0] < 0 or head[0] >= WIDTH or head[1] < 0 or head[1] >= HEIGHT:
                running = False
                break

            
            if head in snake:
                running = False
                break

            snake.insert(0, head)

        
            if head == food:
                score += 1
                food = random_food(snake)
            else:
                snake.pop()

     
            screen.fill(BLACK)
            draw_grid()
            pygame.draw.rect(screen, RED, (*food, CELL, CELL))
            for i, segment in enumerate(snake):
                color = GREEN if i == 0 else DARK_GREEN
                pygame.draw.rect(screen, color, (*segment, CELL, CELL))

            score_text = font.render(f"Счёт: {score}", True, WHITE)
            screen.blit(score_text, (10, 10))
            pygame.display.flip()

        if not game_over(score):
            break


if __name__ == "__main__":
    main()