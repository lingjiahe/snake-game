"""
貪吃蛇遊戲 - Snake Game
使用 Pygame 製作
"""

import pygame
import random
import sys

# 初始化
pygame.init()

# 畫面設定
WIDTH = 640
HEIGHT = 480
CELL_SIZE = 20
FPS = 10

# 顏色
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 150, 0)
RED = (200, 0, 0)
GRAY = (100, 100, 100)

# 方向
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# 初始化畫面
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("貪吃蛇 - Snake Game")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

class Snake:
    def __init__(self):
        self.body = [(WIDTH//2, HEIGHT//2)]
        self.direction = RIGHT
        self.grow = False
    
    def move(self):
        head = self.body[0]
        new_head = (head[0] + self.direction[0] * CELL_SIZE,
                    head[1] + self.direction[1] * CELL_SIZE)
        
        # 撞牆 = 死亡
        if new_head[0] < 0 or new_head[0] >= WIDTH:
            return False
        if new_head[1] < 0 or new_head[1] >= HEIGHT:
            return False
        
        # 撞到自己 = 死亡
        if new_head in self.body:
            return False
        
        self.body.insert(0, new_head)
        
        if not self.grow:
            self.body.pop()
        else:
            self.grow = False
        
        return True
    
    def draw(self):
        for i, segment in enumerate(self.body):
            rect = pygame.Rect(segment[0], segment[1], CELL_SIZE - 2, CELL_SIZE - 2)
            if i == 0:
                pygame.draw.rect(screen, GREEN, rect)
            else:
                pygame.draw.rect(screen, DARK_GREEN, rect)
    
    def get_head(self):
        return self.body[0]

class Food:
    def __init__(self):
        self.position = (0, 0)
        self.spawn()
    
    def spawn(self):
        x = random.randint(0, (WIDTH - CELL_SIZE) // CELL_SIZE) * CELL_SIZE
        y = random.randint(0, (HEIGHT - CELL_SIZE) // CELL_SIZE) * CELL_SIZE
        self.position = (x, y)
    
    def draw(self):
        rect = pygame.Rect(self.position[0], self.position[1], CELL_SIZE - 2, CELL_SIZE - 2)
        pygame.draw.rect(screen, RED, rect)

def show_game_over(score):
    screen.fill(BLACK)
    text1 = font.render("遊戲結束！", True, WHITE)
    text2 = font.render(f"分數: {score}", True, WHITE)
    text3 = font.render("按 ESC 或 關閉視窗 離開", True, GRAY)
    
    screen.blit(text1, (WIDTH//2 - text1.get_width()//2, HEIGHT//2 - 60))
    screen.blit(text2, (WIDTH//2 - text2.get_width()//2, HEIGHT//2))
    screen.blit(text3, (WIDTH//2 - text3.get_width()//2, HEIGHT//2 + 60))
    pygame.display.flip()

def main():
    snake = Snake()
    food = Food()
    score = 0
    running = True
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_UP and snake.direction != DOWN:
                    snake.direction = UP
                elif event.key == pygame.K_DOWN and snake.direction != UP:
                    snake.direction = DOWN
                elif event.key == pygame.K_LEFT and snake.direction != RIGHT:
                    snake.direction = LEFT
                elif event.key == pygame.K_RIGHT and snake.direction != LEFT:
                    snake.direction = RIGHT
        
        # 移動蛇
        if not snake.move():
            show_game_over(score)
            waiting = True
            while waiting:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        waiting = False
                        running = False
                    elif event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_ESCAPE:
                            waiting = False
                            running = False
            break
        
        # 檢查吃到食物
        if snake.get_head() == food.position:
            snake.grow = True
            score += 10
            food.spawn()
        
        # 繪製
        screen.fill(BLACK)
        snake.draw()
        food.draw()
        
        # 顯示分數
        score_text = font.render(f"分數: {score}", True, WHITE)
        screen.blit(score_text, (10, 10))
        
        pygame.display.flip()
        clock.tick(FPS)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
