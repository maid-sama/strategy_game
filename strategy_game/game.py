# game.py
import pygame
from settings import *
from board import Board
from ai import AI

class Game:
    def __init__(self):
        self.board = Board()
        self.current_player = 1  # 1 - человек, 2 - компьютер
        self.selected_unit = None
        self.possible_moves = []  # список клеток для подсветки
        self.ai = AI(self.board)
        self.winner = None
        self.game_over = False
        # Для анимации задержки (чтобы ИИ не делал ход мгновенно)
        self.ai_timer = 0
        self.ai_thinking = False

    def handle_click(self, mouse_pos):
        if self.game_over or self.current_player != 1:
            return
        x, y = mouse_pos
        col = x // CELL_SIZE
        row = y // CELL_SIZE
        if not (0 <= col < COLS and 0 <= row < ROWS):
            return
        # Если нет выбранного юнита – пытаемся выбрать своего
        if self.selected_unit is None:
            unit = self.board.get_unit_at(col, row)
            if unit and unit.player == 1 and unit.is_alive():
                self.selected_unit = unit
                # Вычисляем возможные ходы (соседние клетки)
                self.possible_moves = self.board.get_neighbors(col, row)
            return
        # Если юнит уже выбран
        # Проверяем, кликнули ли по одной из возможных клеток
        if (col, row) in self.possible_moves:
            # Пытаемся совершить действие
            dx = col - self.selected_unit.x
            dy = row - self.selected_unit.y
            # Проверяем, что это сосед (dx,dy) в пределах [-1,0,1] и не диагональ
            if abs(dx) + abs(dy) == 1:
                success = self.board.move_unit(self.selected_unit, dx, dy)
                if success:
                    # Ход сделан – переключить игрока
                    self.selected_unit = None
                    self.possible_moves = []
                    self.end_turn()
                    return
        # Если кликнули на другого своего юнита – перевыбрать
        unit = self.board.get_unit_at(col, row)
        if unit and unit.player == 1 and unit.is_alive() and unit != self.selected_unit:
            self.selected_unit = unit
            self.possible_moves = self.board.get_neighbors(col, row)
            return
        # Иначе снять выделение
        self.selected_unit = None
        self.possible_moves = []

    def end_turn(self):
        # Проверка победы
        if self.check_winner():
            return
        # Переключить игрока
        self.current_player = 2 if self.current_player == 1 else 1
        if self.current_player == 2:
            self.ai_thinking = True
            self.ai_timer = pygame.time.get_ticks()

    def check_winner(self):
        p1 = self.board.get_all_units(1)
        p2 = self.board.get_all_units(2)
        if not p1:
            self.winner = 2
            self.game_over = True
            return True
        if not p2:
            self.winner = 1
            self.game_over = True
            return True
        return False

    def update(self):
        # Если сейчас ход компьютера
        if self.current_player == 2 and not self.game_over and self.ai_thinking:
            # Задержка 0.5 секунды, чтобы игрок видел ход
            if pygame.time.get_ticks() - self.ai_timer > 500:
                self.ai.make_move()
                # Проверка победы после хода ИИ
                if self.check_winner():
                    self.ai_thinking = False
                    return
                self.current_player = 1
                self.ai_thinking = False
                # Очистить выделение
                self.selected_unit = None
                self.possible_moves = []

    def draw(self, screen):
        self.board.draw(screen)
        # Подсветка выбранного юнита и возможных ходов
        if self.selected_unit:
            x = self.selected_unit.x * CELL_SIZE
            y = self.selected_unit.y * CELL_SIZE
            s = pygame.Surface((CELL_SIZE, CELL_SIZE), pygame.SRCALPHA)
            s.fill((255, 255, 0, 80))
            screen.blit(s, (x, y))
        for (cx, cy) in self.possible_moves:
            x = cx * CELL_SIZE
            y = cy * CELL_SIZE
            s = pygame.Surface((CELL_SIZE, CELL_SIZE), pygame.SRCALPHA)
            s.fill((0, 255, 0, 60))
            screen.blit(s, (x, y))
        # Если игра окончена – показать сообщение
        if self.game_over:
            font = pygame.font.SysFont(None, 50)
            text = font.render(f"Победил игрок {self.winner}!", True, WHITE)
            text_rect = text.get_rect(center=(WIDTH//2, HEIGHT//2))
            pygame.draw.rect(screen, BLACK, (text_rect.x-10, text_rect.y-10, text_rect.width+20, text_rect.height+20))
            screen.blit(text, text_rect)