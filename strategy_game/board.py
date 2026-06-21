# board.py
import pygame
from settings import *
from unit import Unit

class Board:
    def __init__(self):
        self.grid = [[None for _ in range(COLS)] for _ in range(ROWS)]
        self.units = []  # все юниты
        self.create_units()

    def create_units(self):
        # Игрок 1 (синие) – слева
        for i in range(3):
            unit = Unit(0, i+2, 1)  # колонка 0, строки 2,3,4
            self.add_unit(unit)
        # Игрок 2 (красные) – справа
        for i in range(3):
            unit = Unit(COLS-1, i+2, 2)
            self.add_unit(unit)

    def add_unit(self, unit):
        self.grid[unit.y][unit.x] = unit
        self.units.append(unit)

    def remove_unit(self, unit):
        self.grid[unit.y][unit.x] = None
        if unit in self.units:
            self.units.remove(unit)

    def move_unit(self, unit, dx, dy):
        nx = unit.x + dx
        ny = unit.y + dy
        if not (0 <= nx < COLS and 0 <= ny < ROWS):
            return False
        target = self.grid[ny][nx]
        if target is None:
            # Перемещение
            self.grid[unit.y][unit.x] = None
            unit.set_pos(nx, ny)
            self.grid[ny][nx] = unit
            return True
        elif target.player != unit.player and target.is_alive():
            # Атака
            target.take_damage(unit.attack)
            if not target.is_alive():
                self.remove_unit(target)
            return True
        return False

    def get_unit_at(self, x, y):
        if 0 <= x < COLS and 0 <= y < ROWS:
            return self.grid[y][x]
        return None

    def get_all_units(self, player=None):
        if player is None:
            return self.units
        return [u for u in self.units if u.player == player and u.is_alive()]

    def get_neighbors(self, x, y):
        # возвращает список (nx, ny) для четырёх направлений
        dirs = [(0,1),(0,-1),(1,0),(-1,0)]
        result = []
        for dx, dy in dirs:
            nx, ny = x+dx, y+dy
            if 0 <= nx < COLS and 0 <= ny < ROWS:
                result.append((nx, ny))
        return result

    def draw(self, screen):
        # Рисуем сетку
        for row in range(ROWS):
            for col in range(COLS):
                color = GREEN if (row+col) % 2 == 0 else DARK_GREEN
                rect = pygame.Rect(col*CELL_SIZE, row*CELL_SIZE, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(screen, color, rect)
        # Рисуем всех живых юнитов
        for unit in self.units:
            if unit.is_alive():
                unit.draw(screen)