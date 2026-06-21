# unit.py
import pygame
from settings import *

class Unit:
    def __init__(self, x, y, player, hp=UNIT_HP, attack=UNIT_ATTACK):
        self.x = x
        self.y = y
        self.player = player  # 1 или 2
        self.hp = hp
        self.max_hp = hp
        self.attack = attack
        self.alive = True

    def take_damage(self, damage):
        self.hp -= damage
        if self.hp <= 0:
            self.hp = 0
            self.alive = False

    def is_alive(self):
        return self.alive

    def draw(self, screen):
        if not self.alive:
            return
        x = self.x * CELL_SIZE + CELL_SIZE // 2
        y = self.y * CELL_SIZE + CELL_SIZE // 2
        color = BLUE if self.player == 1 else RED
        pygame.draw.circle(screen, color, (x, y), CELL_SIZE // 3)
        # Рисуем HP
        font = pygame.font.SysFont(None, 20)
        text = font.render(str(self.hp), True, WHITE)
        text_rect = text.get_rect(center=(x, y))
        screen.blit(text, text_rect)
        # Ободок
        pygame.draw.circle(screen, BLACK, (x, y), CELL_SIZE // 3, 2)

    def get_pos(self):
        return (self.x, self.y)

    def set_pos(self, x, y):
        self.x = x
        self.y = y