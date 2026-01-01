"""
Pygame Snake — a replacement for the tkinter version.

Run:
  python3 snake_pygame.py

Controls:
  Arrow keys — move
  Space — restart after game over
  Esc or window close — quit

Requires: pygame (pip install pygame)
"""

import sys
import random
import pygame


CELL_SIZE = 30
GRID_WIDTH = 40
GRID_HEIGHT = 25
WIDTH = CELL_SIZE * GRID_WIDTH
HEIGHT = CELL_SIZE * GRID_HEIGHT
FPS = 10


class SnakeGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Snake (pygame)")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.reset()

    def reset(self):
        cx = GRID_WIDTH // 2
        cy = GRID_HEIGHT // 2
        self.snake = [(cx - i, cy) for i in range(3)]
        self.direction = (1, 0)
        self.place_food()
        self.score = 0
        self.game_over = False

    def place_food(self):
        empty = [(x, y) for x in range(GRID_WIDTH) for y in range(GRID_HEIGHT) if (x, y) not in self.snake]
        self.food = random.choice(empty) if empty else None

    def handle_event(self, event):
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()
            if event.key == pygame.K_SPACE and self.game_over:
                self.reset()
            if not self.game_over:
                if event.key == pygame.K_UP:
                    self.change_dir((0, -1))
                elif event.key == pygame.K_DOWN:
                    self.change_dir((0, 1))
                elif event.key == pygame.K_LEFT:
                    self.change_dir((-1, 0))
                elif event.key == pygame.K_RIGHT:
                    self.change_dir((1, 0))

    def change_dir(self, new_dir):
        # Prevent reversing
        if (new_dir[0] == -self.direction[0] and new_dir[1] == -self.direction[1]):
            return
        self.direction = new_dir

    def update(self):
        if self.game_over:
            return
        head = self.snake[0]
        new_head = (head[0] + self.direction[0], head[1] + self.direction[1])

        # Wall collision
        if not (0 <= new_head[0] < GRID_WIDTH and 0 <= new_head[1] < GRID_HEIGHT):
            self.game_over = True
            return

        # Self collision
        if new_head in self.snake:
            self.game_over = True
            return

        self.snake.insert(0, new_head)
        if self.food and new_head == self.food:
            self.score += 1
            self.place_food()
        else:
            self.snake.pop()

    def draw_cell(self, pos, color):
        x, y = pos
        rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(self.screen, color, rect)

    def draw(self):
        self.screen.fill((0, 0, 0))
        # draw food
        if self.food:
            self.draw_cell(self.food, (200, 30, 30))
        # draw snake
        for i, seg in enumerate(self.snake):
            color = (120, 255, 120) if i == 0 else (0, 180, 0)
            self.draw_cell(seg, color)

        # draw score
        score_surf = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
        self.screen.blit(score_surf, (8, 8))

        if self.game_over:
            over_surf = self.font.render("Game Over - Space to restart", True, (255, 255, 255))
            r = over_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2))
            self.screen.blit(over_surf, r)

        pygame.display.flip()

    def run(self):
        while True:
            for event in pygame.event.get():
                self.handle_event(event)

            self.update()
            self.draw()
            self.clock.tick(FPS)


def main():
    game = SnakeGame()
    game.run()


if __name__ == "__main__":
    main()
