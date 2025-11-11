import pygame
import random
import sys
import time
from pygame.locals import *

# 初始化pygame
pygame.init()
pygame.font.init()

# 游戏常量
WIDTH, HEIGHT = 800, 600
FPS = 60
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# 设置游戏窗口
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("接单词游戏")
clock = pygame.time.Clock()

# 加载字体
try:
    font = pygame.font.SysFont("SimHei", 30)
    large_font = pygame.font.SysFont("SimHei", 50)
except:
    font = pygame.font.SysFont(None, 30)
    large_font = pygame.font.SysFont(None, 50)

# 单词列表
word_list = [
    "apple", "banana", "cherry", "date", "elderberry",
    "fig", "grape", "kiwi", "lemon", "mango",
    "orange", "pear", "quince", "raspberry", "strawberry",
    "tangerine", "watermelon", "computer", "program", "python",
    "game", "learning", "teacher", "student", "book"
]


class Word:
    def __init__(self):
        self.text = random.choice(word_list)
        self.x = random.randint(50, WIDTH - 150)
        self.y = -50
        self.speed = random.uniform(1, 3)
        self.rotation = 0
        self.rotation_speed = random.uniform(-2, 2)

    def update(self, speed_multiplier=1):
        self.y += self.speed * speed_multiplier
        self.rotation += self.rotation_speed

    def draw(self):
        # 创建带旋转效果的文字
        text_surface = font.render(self.text, True, BLACK)
        rotated_surface = pygame.transform.rotate(text_surface, self.rotation)
        rotated_rect = rotated_surface.get_rect(center=(self.x, self.y))
        screen.blit(rotated_surface, rotated_rect)

    def is_off_screen(self):
        return self.y > HEIGHT + 50


class Game:
    def __init__(self):
        self.words = []
        self.score = 0
        self.input_text = ""
        self.game_over = False
        self.start_time = time.time()
        self.last_spawn_time = time.time()
        self.spawn_interval = 5  # 初始生成间隔（秒）
        self.speed_increase_rate = 0.01  # 速度增加率

    def spawn_word(self):
        current_time = time.time()
        if current_time - self.last_spawn_time > self.spawn_interval:
            self.words.append(Word())
            self.last_spawn_time = current_time
            # 逐渐缩短生成间隔，增加游戏难度
            self.spawn_interval = max(1, self.spawn_interval - 0.05)

    def update(self):
        if self.game_over:
            return

        # 计算速度乘数（随时间增加）
        elapsed_time = time.time() - self.start_time
        speed_multiplier = 1 + (elapsed_time * self.speed_increase_rate)

        self.spawn_word()

        # 更新所有单词
        for word in self.words[:]:
            word.update(speed_multiplier)
            if word.is_off_screen():
                self.words.remove(word)
                self.game_over = True  # 单词到达底部，游戏结束

    def check_input(self):
        for word in self.words[:]:
            if word.text == self.input_text:
                self.words.remove(word)
                self.score += len(self.input_text)  # 根据单词长度计分
                self.input_text = ""
                return True
        return False

    def draw(self):
        screen.fill(WHITE)

        # 绘制所有单词
        for word in self.words:
            word.draw()

        # 绘制输入框
        input_box = pygame.Rect(50, HEIGHT - 80, WIDTH - 100, 50)
        pygame.draw.rect(screen, BLUE, input_box, 2)
        text_surface = font.render(self.input_text, True, BLACK)
        screen.blit(text_surface, (input_box.x + 10, input_box.y + 10))

        # 绘制分数
        score_text = font.render(f"分数: {self.score}", True, BLACK)
        screen.blit(score_text, (50, 20))

        # 绘制游戏结束画面
        if self.game_over:
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 128))
            screen.blit(overlay, (0, 0))

            game_over_text = large_font.render("游戏结束", True, RED)
            final_score_text = font.render(f"最终分数: {self.score}", True, WHITE)
            restart_text = font.render("按R键重新开始", True, WHITE)

            screen.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 2 - 50))
            screen.blit(final_score_text, (WIDTH // 2 - final_score_text.get_width() // 2, HEIGHT // 2 + 20))
            screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + 60))

    def reset(self):
        self.__init__()


def main():
    game = Game()

    running = True
    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            elif event.type == KEYDOWN:
                if game.game_over:
                    if event.key == K_r:
                        game.reset()
                else:
                    if event.key == K_RETURN:
                        game.check_input()
                    elif event.key == K_BACKSPACE:
                        game.input_text = game.input_text[:-1]
                    elif event.unicode.isalpha():
                        game.input_text += event.unicode.lower()

        game.update()
        game.draw()
        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()