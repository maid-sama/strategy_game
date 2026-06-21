# ai.py
import random
from board import Board
from unit import Unit
from settings import COLS, ROWS

class AI:
    def __init__(self, board):
        self.board = board

    def make_move(self):
        # Получить всех живых юнитов игрока 2
        my_units = self.board.get_all_units(player=2)
        if not my_units:
            return
        # Случайный порядок
        random.shuffle(my_units)
        for unit in my_units:
            # Найти ближайшего врага
            enemies = self.board.get_all_units(player=1)
            if not enemies:
                return
            # Выбираем ближайшего по манхэттенскому расстоянию
            target = min(enemies, key=lambda e: abs(e.x - unit.x) + abs(e.y - unit.y))
            dx = 0
            dy = 0
            if target.x > unit.x:
                dx = 1
            elif target.x < unit.x:
                dx = -1
            elif target.y > unit.y:
                dy = 1
            elif target.y < unit.y:
                dy = -1
            # Если рядом (расстояние 1), то атакуем, иначе двигаемся
            if abs(target.x - unit.x) + abs(target.y - unit.y) == 1:
                # Атака (используем move_unit с нужным dx,dy)
                # Определяем направление к врагу
                if target.x == unit.x and target.y == unit.y + 1:
                    self.board.move_unit(unit, 0, 1)
                elif target.x == unit.x and target.y == unit.y - 1:
                    self.board.move_unit(unit, 0, -1)
                elif target.x == unit.x + 1 and target.y == unit.y:
                    self.board.move_unit(unit, 1, 0)
                elif target.x == unit.x - 1 and target.y == unit.y:
                    self.board.move_unit(unit, -1, 0)
                return  # сделали ход
            else:
                # Попытаться двигаться в направлении врага
                # Проверим, можно ли так сдвинуться (клетка свободна или враг)
                # Но чтобы не усложнять, просто попробуем сдвинуть на (dx, dy)
                # Если не получится, попробуем другие варианты
                if self.try_move(unit, dx, dy):
                    return
                # Попробуем другие направления
                dirs = [(1,0),(-1,0),(0,1),(0,-1)]
                random.shuffle(dirs)
                for dxx, dyy in dirs:
                    if self.try_move(unit, dxx, dyy):
                        return

    def try_move(self, unit, dx, dy):
        nx = unit.x + dx
        ny = unit.y + dy
        if not (0 <= nx < COLS and 0 <= ny < ROWS):
            return False
        target = self.board.grid[ny][nx]
        if target is None:
            # перемещаем
            self.board.grid[unit.y][unit.x] = None
            unit.set_pos(nx, ny)
            self.board.grid[ny][nx] = unit
            return True
        elif target.player != unit.player and target.is_alive():
            # атакуем
            target.take_damage(unit.attack)
            if not target.is_alive():
                self.board.remove_unit(target)
            return True
        return False