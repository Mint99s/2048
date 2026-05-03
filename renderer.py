# -*- coding: utf-8 -*-
"""
渲染器模块
绘制UI、方块、分数、动画
"""

import pygame
from config import (
    WINDOW_WIDTH, WINDOW_HEIGHT, BG_COLOR, BOARD_COLOR,
    CELL_SIZE, CELL_MARGIN, GRID_SIZE,
    BOARD_X, BOARD_Y, BOARD_WIDTH, BOARD_HEIGHT,
    TEXT_COLOR_TITLE, TEXT_COLOR_SCORE_BG,
    TEXT_COLOR_SCORE_LABEL, TEXT_COLOR_SCORE_VALUE,
    OVERLAY_COLOR, GAME_OVER_TEXT_COLOR, WIN_TEXT_COLOR,
    BUTTON_COLOR, BUTTON_HOVER_COLOR, BUTTON_TEXT_COLOR,
    FONT_TITLE, FONT_SCORE_LABEL, FONT_SCORE_VALUE,
    FONT_BUTTON, FONT_GAME_OVER, FONT_GAME_OVER_SUB,
    ANIMATION_FRAMES, EMPTY_CELL_COLOR
)
from utils import (
    grid_to_pixel, draw_text, draw_rounded_rect, draw_cell,
    interpolate_pos, ease_out_cubic
)


class Renderer:
    """游戏渲染器类"""
    
    def __init__(self, screen):
        """
        初始化渲染器
        
        Args:
            screen: pygame的显示表面
        """
        self.screen = screen
        self.animation_progress = 0.0
        self.is_animating = False
        self.current_animations = []
        self.current_new_tiles = []
        self.current_grid = None
        
        # 按钮区域
        self.new_game_button = None
        self.undo_button = None
        self.continue_button = None
        self.try_again_button = None
        
        # 鼠标悬停状态
        self.hovered_button = None
    
    def start_animation(self, animations, new_tiles, grid):
        """
        开始动画
        
        Args:
            animations: 动画列表
            new_tiles: 新方块列表
            grid: 最终的网格状态
        """
        self.current_animations = animations
        self.current_new_tiles = new_tiles
        self.current_grid = grid
        self.animation_progress = 0.0
        self.is_animating = True
    
    def update_animation(self):
        """更新动画进度"""
        if self.is_animating:
            self.animation_progress += 1.0 / ANIMATION_FRAMES
            if self.animation_progress >= 1.0:
                self.animation_progress = 1.0
                self.is_animating = False
    
    def is_animation_done(self):
        """检查动画是否完成"""
        return not self.is_animating
    
    def draw_background(self):
        """绘制背景"""
        self.screen.fill(BG_COLOR)
    
    def draw_title(self):
        """绘制2048标题"""
        draw_text(self.screen, "2048", 80, 80, FONT_TITLE, TEXT_COLOR_TITLE, center=True)
    
    def draw_score_panel(self, score, high_score):
        """
        绘制分数面板
        
        Args:
            score: 当前分数
            high_score: 最高分
        """
        # 分数标签背景
        score_box_x = 300
        score_box_y = 30
        score_box_w = 80
        score_box_h = 60
        
        # 最高分背景
        high_box_x = 395
        high_box_y = 30
        high_box_w = 80
        high_box_h = 60
        
        # 绘制圆角矩形背景
        draw_rounded_rect(self.screen, TEXT_COLOR_SCORE_BG, 
                         (score_box_x, score_box_y, score_box_w, score_box_h), 8)
        draw_rounded_rect(self.screen, TEXT_COLOR_SCORE_BG,
                         (high_box_x, high_box_y, high_box_w, high_box_h), 8)
        
        # 绘制标签
        draw_text(self.screen, "分数", score_box_x + score_box_w // 2, 
                 score_box_y + 15, FONT_SCORE_LABEL, TEXT_COLOR_SCORE_LABEL, center=True)
        draw_text(self.screen, "最高分", high_box_x + high_box_w // 2,
                 high_box_y + 15, FONT_SCORE_LABEL, TEXT_COLOR_SCORE_LABEL, center=True)
        
        # 绘制分数值
        draw_text(self.screen, str(score), score_box_x + score_box_w // 2,
                 score_box_y + 42, FONT_SCORE_VALUE, TEXT_COLOR_SCORE_VALUE, center=True)
        draw_text(self.screen, str(high_score), high_box_x + high_box_w // 2,
                 high_box_y + 42, FONT_SCORE_VALUE, TEXT_COLOR_SCORE_VALUE, center=True)
    
    def draw_board(self):
        """绘制棋盘背景"""
        draw_rounded_rect(self.screen, BOARD_COLOR,
                         (BOARD_X, BOARD_Y, BOARD_WIDTH, BOARD_HEIGHT), 10)
    
    def draw_empty_cells(self):
        """绘制空单元格"""
        for row in range(GRID_SIZE):
            for col in range(GRID_SIZE):
                x, y = grid_to_pixel(row, col)
                draw_rounded_rect(self.screen, EMPTY_CELL_COLOR,
                                 (x, y, CELL_SIZE, CELL_SIZE), 8)
    
    def draw_static_cells(self, grid):
        """
        绘制静态方块（没有动画时）
        
        Args:
            grid: 4x4网格
        """
        for row in range(GRID_SIZE):
            for col in range(GRID_SIZE):
                value = grid[row][col]
                if value > 0:
                    x, y = grid_to_pixel(row, col)
                    draw_cell(self.screen, value, x, y)
    
    def draw_animated_cells(self, grid):
        """
        绘制带动画的方块
        
        Args:
            grid: 当前网格
        """
        # 使用缓动函数
        eased_progress = ease_out_cubic(self.animation_progress)
        
        # 收集需要绘制的方块
        animated_cells = {}  # (row, col): [(value, scale, alpha), ...]
        
        # 1. 先绘制所有静态的方块（不参与动画的）
        for row in range(GRID_SIZE):
            for col in range(GRID_SIZE):
                value = grid[row][col]
                if value > 0:
                    key = (row, col)
                    animated_cells[key] = [(value, 1.0, 1.0)]
        
        # 2. 处理移动动画
        for anim in self.current_animations:
            anim_type = anim['type']
            from_row, from_col = anim['from']
            to_row, to_col = anim['to']
            value = anim['value']
            
            # 计算插值位置
            from_pos = grid_to_pixel(from_row, from_col)
            to_pos = grid_to_pixel(to_row, to_col)
            current_pos = interpolate_pos(from_pos, to_pos, eased_progress)
            
            # 绘制移动中的方块
            if anim_type == 'move':
                # 从源位置移除（会被静态覆盖），在动画位置绘制
                draw_cell(self.screen, value, current_pos[0], current_pos[1])
            elif anim_type == 'merge':
                # 合并时，两个方块都移动到目标位置
                draw_cell(self.screen, value, current_pos[0], current_pos[1])
        
        # 3. 绘制新出现的方块（缩放动画）
        for new_tile in self.current_new_tiles:
            row, col, value = new_tile
            # 只有当动画进行到一半以上时才显示新方块
            if self.animation_progress > 0.5:
                scale_progress = (self.animation_progress - 0.5) * 2  # 0.5-1.0 映射到 0.0-1.0
                scale = ease_out_cubic(scale_progress)
                x, y = grid_to_pixel(row, col)
                # 先覆盖掉静态的
                draw_rounded_rect(self.screen, EMPTY_CELL_COLOR, (x, y, CELL_SIZE, CELL_SIZE), 8)
                # 然后绘制缩放的
                draw_cell(self.screen, value, x, y, scale=scale)
    
    def draw_buttons(self, can_undo):
        """
        绘制按钮
        
        Args:
            can_undo: 是否可以撤销
        """
        button_y = 110
        button_h = 40
        
        # 新游戏按钮
        new_game_x = 300
        new_game_w = 80
        self.new_game_button = pygame.Rect(new_game_x, button_y, new_game_w, button_h)
        
        # 撤销按钮
        undo_x = 395
        undo_w = 80
        self.undo_button = pygame.Rect(undo_x, button_y, undo_w, button_h)
        
        # 检查鼠标悬停
        mouse_pos = pygame.mouse.get_pos()
        self.hovered_button = None
        
        # 绘制新游戏按钮
        if self.new_game_button.collidepoint(mouse_pos):
            color = BUTTON_HOVER_COLOR
            self.hovered_button = 'new_game'
        else:
            color = BUTTON_COLOR
        draw_rounded_rect(self.screen, color,
                         (new_game_x, button_y, new_game_w, button_h), 8)
        draw_text(self.screen, "新游戏", new_game_x + new_game_w // 2,
                 button_y + button_h // 2, FONT_BUTTON, BUTTON_TEXT_COLOR, center=True)
        
        # 绘制撤销按钮
        if can_undo:
            if self.undo_button.collidepoint(mouse_pos):
                color = BUTTON_HOVER_COLOR
                self.hovered_button = 'undo'
            else:
                color = BUTTON_COLOR
        else:
            color = (180, 180, 180)  # 禁用状态颜色
        
        draw_rounded_rect(self.screen, color,
                         (undo_x, button_y, undo_w, button_h), 8)
        draw_text(self.screen, "撤销", undo_x + undo_w // 2,
                 button_y + button_h // 2, FONT_BUTTON, BUTTON_TEXT_COLOR, center=True)
    
    def draw_game_over_overlay(self, won=False):
        """
        绘制游戏结束覆盖层
        
        Args:
            won: 是否获胜
        """
        # 创建半透明覆盖层
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        overlay.fill(OVERLAY_COLOR)
        self.screen.blit(overlay, (0, 0))
        
        # 绘制文字
        if won:
            title_text = "你赢了！"
            text_color = WIN_TEXT_COLOR
        else:
            title_text = "游戏结束！"
            text_color = GAME_OVER_TEXT_COLOR
        
        draw_text(self.screen, title_text, WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 60,
                 FONT_GAME_OVER, text_color, center=True)
        
        # 绘制按钮
        button_y = WINDOW_HEIGHT // 2 + 20
        button_w = 140
        button_h = 50
        
        # 继续游戏按钮（仅获胜时显示）
        if won:
            continue_x = (WINDOW_WIDTH - button_w) // 2 - 80
            self.continue_button = pygame.Rect(continue_x, button_y, button_w, button_h)
            
            mouse_pos = pygame.mouse.get_pos()
            if self.continue_button.collidepoint(mouse_pos):
                color = BUTTON_HOVER_COLOR
                self.hovered_button = 'continue'
            else:
                color = BUTTON_COLOR
            
            draw_rounded_rect(self.screen, color,
                             (continue_x, button_y, button_w, button_h), 8)
            draw_text(self.screen, "继续游戏", continue_x + button_w // 2,
                     button_y + button_h // 2, FONT_BUTTON, BUTTON_TEXT_COLOR, center=True)
            
            # 再试一次按钮
            try_again_x = (WINDOW_WIDTH - button_w) // 2 + 80
        else:
            try_again_x = (WINDOW_WIDTH - button_w) // 2
            self.continue_button = None
        
        self.try_again_button = pygame.Rect(try_again_x, button_y, button_w, button_h)
        
        mouse_pos = pygame.mouse.get_pos()
        if self.try_again_button and self.try_again_button.collidepoint(mouse_pos):
            color = BUTTON_HOVER_COLOR
            self.hovered_button = 'try_again'
        else:
            color = BUTTON_COLOR
        
        draw_rounded_rect(self.screen, color,
                         (try_again_x, button_y, button_w, button_h), 8)
        draw_text(self.screen, "再试一次", try_again_x + button_w // 2,
                 button_y + button_h // 2, FONT_BUTTON, BUTTON_TEXT_COLOR, center=True)
    
    def draw_instructions(self):
        """绘制操作提示"""
        text = "使用方向键移动方块，相同数字合并"
        draw_text(self.screen, text, WINDOW_WIDTH // 2, 550,
                 FONT_GAME_OVER_SUB, TEXT_COLOR_TITLE, center=True)
    
    def render(self, board, game_state='playing'):
        """
        渲染整个游戏画面
        
        Args:
            board: Board对象
            game_state: 游戏状态 ('playing', 'won', 'game_over')
        """
        # 绘制背景
        self.draw_background()
        
        # 绘制标题和分数
        self.draw_title()
        self.draw_score_panel(board.get_score(), board.get_high_score())
        
        # 绘制按钮
        can_undo = len(board.history) > 0 and not board.is_animating
        self.draw_buttons(can_undo)
        
        # 绘制棋盘和方块
        self.draw_board()
        self.draw_empty_cells()
        
        if self.is_animating and self.current_grid is not None:
            # 绘制动画方块
            self.draw_animated_cells(self.current_grid)
        else:
            # 绘制静态方块
            self.draw_static_cells(board.get_grid())
        
        # 绘制操作提示
        self.draw_instructions()
        
        # 绘制游戏结束/胜利覆盖层
        if game_state == 'won':
            self.draw_game_over_overlay(won=True)
        elif game_state == 'game_over':
            self.draw_game_over_overlay(won=False)
    
    def handle_click(self, pos):
        """
        处理点击事件
        
        Args:
            pos: (x, y) 鼠标位置
        
        Returns:
            'new_game', 'undo', 'continue', 'try_again' 或 None
        """
        if self.new_game_button and self.new_game_button.collidepoint(pos):
            return 'new_game'
        if self.undo_button and self.undo_button.collidepoint(pos):
            return 'undo'
        if self.continue_button and self.continue_button.collidepoint(pos):
            return 'continue'
        if self.try_again_button and self.try_again_button.collidepoint(pos):
            return 'try_again'
        return None
