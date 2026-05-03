# -*- coding: utf-8 -*-
"""
2048游戏配置文件
定义颜色、尺寸、字体等常量
"""

import pygame

# 初始化pygame
pygame.init()

# ==================== 窗口设置 ====================
WINDOW_WIDTH = 500
WINDOW_HEIGHT = 600
WINDOW_TITLE = "2048 游戏"
FPS = 60

# ==================== 棋盘设置 ====================
GRID_SIZE = 4
CELL_SIZE = 100
CELL_MARGIN = 15
GRID_PADDING = 20
BOARD_WIDTH = CELL_SIZE * GRID_SIZE + CELL_MARGIN * (GRID_SIZE + 1)
BOARD_HEIGHT = BOARD_WIDTH
BOARD_X = (WINDOW_WIDTH - BOARD_WIDTH) // 2
BOARD_Y = 180

# ==================== 动画设置 ====================
ANIMATION_SPEED = 8  # 移动动画速度
ANIMATION_FRAMES = 12  # 动画帧数

# ==================== 颜色定义 ====================
# 背景色
BG_COLOR = (250, 248, 239)
BOARD_COLOR = (187, 173, 160)
EMPTY_CELL_COLOR = (205, 193, 180)

# 方块颜色 (数字: (背景色, 文字色))
CELL_COLORS = {
    0: (205, 193, 180),
    2: (238, 228, 218),
    4: (237, 224, 200),
    8: (242, 177, 121),
    16: (245, 149, 99),
    32: (246, 124, 95),
    64: (246, 94, 59),
    128: (237, 207, 114),
    256: (237, 204, 97),
    512: (237, 200, 80),
    1024: (237, 197, 63),
    2048: (237, 194, 46),
}

# 文字颜色
TEXT_COLOR_DARK = (119, 110, 101)
TEXT_COLOR_LIGHT = (249, 246, 242)
TEXT_COLOR_TITLE = (119, 110, 101)
TEXT_COLOR_SCORE_BG = (187, 173, 160)
TEXT_COLOR_SCORE_LABEL = (238, 228, 218)
TEXT_COLOR_SCORE_VALUE = (255, 255, 255)

# 游戏结束覆盖层
OVERLAY_COLOR = (238, 228, 218, 180)
GAME_OVER_TEXT_COLOR = (119, 110, 101)
WIN_TEXT_COLOR = (119, 110, 101)

# 按钮颜色
BUTTON_COLOR = (143, 122, 102)
BUTTON_HOVER_COLOR = (159, 139, 119)
BUTTON_TEXT_COLOR = (249, 246, 242)

# ==================== 字体设置 ====================
# 尝试使用系统中文字体，避免乱码
def get_font(size, bold=False):
    # Windows系统常见中文字体
    font_names = [
        'simhei',           # 黑体
        'simsun',           # 宋体
        'microsoft yahei',  # 微软雅黑
        'arial',
        None
    ]
    
    for name in font_names:
        try:
            if name:
                font = pygame.font.SysFont(name, size, bold=bold)
            else:
                font = pygame.font.Font(None, size)
            # 测试能否渲染中文
            test = font.render("测试", True, (0, 0, 0))
            return font
        except:
            continue
    return pygame.font.Font(None, size)

# 字体大小
FONT_TITLE = get_font(60, bold=True)
FONT_SCORE_LABEL = get_font(14, bold=True)
FONT_SCORE_VALUE = get_font(28, bold=True)
FONT_CELL_LARGE = get_font(48, bold=True)
FONT_CELL_MEDIUM = get_font(40, bold=True)
FONT_CELL_SMALL = get_font(32, bold=True)
FONT_CELL_TINY = get_font(24, bold=True)
FONT_BUTTON = get_font(20, bold=True)
FONT_GAME_OVER = get_font(48, bold=True)
FONT_GAME_OVER_SUB = get_font(20, bold=False)

# 根据数字大小返回合适的字体
def get_cell_font(value):
    if value < 100:
        return FONT_CELL_LARGE
    elif value < 1000:
        return FONT_CELL_MEDIUM
    elif value < 10000:
        return FONT_CELL_SMALL
    else:
        return FONT_CELL_TINY

# ==================== 游戏设置 ====================
TARGET_SCORE = 2048
START_CELLS = 2
