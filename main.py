# -*- coding: utf-8 -*-
"""
2048游戏主入口
游戏主循环、事件处理
"""

import pygame
import sys

# 设置默认编码，避免Windows控制台乱码
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

from config import (
    WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE, FPS
)
from board import Board
from renderer import Renderer


class Game:
    """2048游戏主类"""
    
    def __init__(self):
        """初始化游戏"""
        # 初始化pygame
        pygame.init()
        
        # 设置中文字体支持（避免乱码）
        pygame.display.set_caption(WINDOW_TITLE)
        
        # 创建窗口
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        
        # 时钟
        self.clock = pygame.time.Clock()
        
        # 游戏状态
        self.board = Board()
        self.renderer = Renderer(self.screen)
        
        # 游戏状态: 'playing', 'won', 'game_over'
        self.game_state = 'playing'
        
        # 动画中不接收输入
        self.input_locked = False
    
    def handle_events(self):
        """处理事件"""
        for event in pygame.event.get():
            # 退出事件
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            # 键盘事件
            if event.type == pygame.KEYDOWN and not self.input_locked:
                self.handle_keyboard(event.key)
            
            # 鼠标点击事件
            if event.type == pygame.MOUSEBUTTONDOWN:
                self.handle_mouse_click(event.pos)
    
    def handle_keyboard(self, key):
        """
        处理键盘事件
        
        Args:
            key: 按键码
        """
        # 只在游戏进行中处理方向键
        if self.game_state == 'playing' and not self.board.is_animating:
            moved = False
            score_added = 0
            
            if key == pygame.K_LEFT or key == pygame.K_a:
                moved, score_added = self.board.move('left')
            elif key == pygame.K_RIGHT or key == pygame.K_d:
                moved, score_added = self.board.move('right')
            elif key == pygame.K_UP or key == pygame.K_w:
                moved, score_added = self.board.move('up')
            elif key == pygame.K_DOWN or key == pygame.K_s:
                moved, score_added = self.board.move('down')
            elif key == pygame.K_z:
                # Ctrl+Z 撤销
                mods = pygame.key.get_mods()
                if mods & pygame.KMOD_CTRL:
                    if self.board.undo():
                        pass
            
            # 如果有移动，开始动画
            if moved:
                self.input_locked = True
                # 保存动画数据
                current_grid = [row[:] for row in self.board.grid]
                self.renderer.start_animation(
                    self.board.animations,
                    self.board.new_tiles,
                    current_grid
                )
                
                # 检查游戏状态
                if self.board.is_won():
                    self.game_state = 'won'
                elif self.board.is_game_over():
                    self.game_state = 'game_over'
    
    def handle_mouse_click(self, pos):
        """
        处理鼠标点击
        
        Args:
            pos: (x, y) 点击位置
        """
        action = self.renderer.handle_click(pos)
        
        if action == 'new_game':
            self.new_game()
        elif action == 'undo':
            if self.game_state == 'playing' and not self.input_locked:
                self.board.undo()
        elif action == 'continue':
            if self.game_state == 'won':
                self.board.continue_playing()
                self.game_state = 'playing'
        elif action == 'try_again':
            self.new_game()
    
    def new_game(self):
        """开始新游戏"""
        self.board.reset()
        self.game_state = 'playing'
        self.input_locked = False
        self.renderer.is_animating = False
    
    def update(self):
        """更新游戏状态"""
        # 更新动画
        if self.renderer.is_animating:
            self.renderer.update_animation()
            
            # 动画完成后解锁输入
            if self.renderer.is_animation_done():
                self.input_locked = False
                self.board.clear_animations()
    
    def render(self):
        """渲染画面"""
        self.renderer.render(self.board, self.game_state)
        pygame.display.flip()
    
    def run(self):
        """运行游戏主循环"""
        print("=" * 50)
        print("2048 游戏")
        print("=" * 50)
        print("操作说明:")
        print("  - 方向键 或 WASD: 移动方块")
        print("  - 新游戏按钮: 重新开始")
        print("  - 撤销按钮: 撤销上一步")
        print("  - Ctrl+Z: 撤销上一步")
        print("=" * 50)
        print("目标: 合成数字 2048!")
        print()
        
        while True:
            # 处理事件
            self.handle_events()
            
            # 更新状态
            self.update()
            
            # 渲染
            self.render()
            
            # 控制帧率
            self.clock.tick(FPS)


def main():
    """主函数"""
    try:
        game = Game()
        game.run()
    except Exception as e:
        print(f"游戏出错: {e}")
        import traceback
        traceback.print_exc()
        pygame.quit()
        sys.exit(1)


if __name__ == "__main__":
    main()
