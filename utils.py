# -*- coding: utf-8 -*-
"""
工具模块
包含辅助函数
"""

from config import (
    BOARD_X, BOARD_Y, CELL_SIZE, CELL_MARGIN,
    CELL_COLORS, TEXT_COLOR_DARK, TEXT_COLOR_LIGHT,
    get_cell_font
)
import pygame


def grid_to_pixel(row, col):
    """
    将网格坐标转换为像素坐标 (左上角)
    
    Args:
        row: 行号 (0-3)
        col: 列号 (0-3)
    
    Returns:
        (x, y): 左上角像素坐标
    """
    x = BOARD_X + CELL_MARGIN + col * (CELL_SIZE + CELL_MARGIN)
    y = BOARD_Y + CELL_MARGIN + row * (CELL_SIZE + CELL_MARGIN)
    return x, y


def get_cell_center(row, col):
    """
    获取网格单元格的中心像素坐标
    
    Args:
        row: 行号
        col: 列号
    
    Returns:
        (center_x, center_y): 中心坐标
    """
    x, y = grid_to_pixel(row, col)
    return x + CELL_SIZE // 2, y + CELL_SIZE // 2


def get_cell_colors(value):
    """
    根据数字值获取方块的背景色和文字色
    
    Args:
        value: 方块上的数字
    
    Returns:
        (bg_color, text_color): 背景色和文字色
    """
    bg_color = CELL_COLORS.get(value, CELL_COLORS[2048])
    if value <= 4:
        text_color = TEXT_COLOR_DARK
    else:
        text_color = TEXT_COLOR_LIGHT
    return bg_color, text_color


def draw_text(surface, text, x, y, font, color, center=True):
    """
    在表面上绘制文字
    
    Args:
        surface: pygame表面
        text: 文字内容
        x, y: 坐标
        font: 字体对象
        color: 颜色
        center: 是否以(x,y)为中心，否则为左上角
    """
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()
    if center:
        text_rect.center = (x, y)
    else:
        text_rect.topleft = (x, y)
    surface.blit(text_surface, text_rect)


def draw_rounded_rect(surface, color, rect, radius=10):
    """
    绘制圆角矩形
    
    Args:
        surface: pygame表面
        color: 颜色
        rect: (x, y, width, height)
        radius: 圆角半径
    """
    x, y, w, h = rect
    
    # 绘制四个角的圆形
    pygame.draw.circle(surface, color, (x + radius, y + radius), radius)
    pygame.draw.circle(surface, color, (x + w - radius, y + radius), radius)
    pygame.draw.circle(surface, color, (x + radius, y + h - radius), radius)
    pygame.draw.circle(surface, color, (x + w - radius, y + h - radius), radius)
    
    # 绘制中间的矩形
    pygame.draw.rect(surface, color, (x + radius, y, w - 2 * radius, h))
    pygame.draw.rect(surface, color, (x, y + radius, w, h - 2 * radius))


def draw_cell(surface, value, x, y, size=None, scale=1.0):
    """
    绘制单个方块
    
    Args:
        surface: pygame表面
        value: 方块上的数字
        x, y: 左上角坐标
        size: 方块大小，默认使用CELL_SIZE
        scale: 缩放比例 (用于动画)
    """
    if size is None:
        size = CELL_SIZE
    
    bg_color, text_color = get_cell_colors(value)
    
    # 计算缩放后的尺寸和位置
    scaled_size = int(size * scale)
    offset_x = (size - scaled_size) // 2
    offset_y = (size - scaled_size) // 2
    
    rect = (x + offset_x, y + offset_y, scaled_size, scaled_size)
    radius = int(10 * scale)
    
    # 绘制圆角矩形背景
    draw_rounded_rect(surface, bg_color, rect, radius)
    
    # 绘制数字 (如果不是0)
    if value > 0:
        font = get_cell_font(value)
        text = str(value)
        center_x = x + size // 2
        center_y = y + size // 2
        
        # 根据缩放调整字体大小
        if scale != 1.0:
            # 简单处理：缩放文字位置
            scaled_font = font  # 暂不实际缩放字体
            draw_text(surface, text, center_x, center_y, scaled_font, text_color, center=True)
        else:
            draw_text(surface, text, center_x, center_y, font, text_color, center=True)


def interpolate(start, end, progress):
    """
    线性插值
    
    Args:
        start: 起始值
        end: 结束值
        progress: 进度 (0.0 - 1.0)
    
    Returns:
        插值结果
    """
    return start + (end - start) * progress


def interpolate_pos(start_pos, end_pos, progress):
    """
    位置插值
    
    Args:
        start_pos: (x1, y1)
        end_pos: (x2, y2)
        progress: 进度 (0.0 - 1.0)
    
    Returns:
        (x, y): 插值后的位置
    """
    x = interpolate(start_pos[0], end_pos[0], progress)
    y = interpolate(start_pos[1], end_pos[1], progress)
    return (int(x), int(y))


def ease_out_quad(progress):
    """
    二次缓动函数 (先快后慢)
    
    Args:
        progress: 0.0 - 1.0
    
    Returns:
        缓动后的值
    """
    return 1 - (1 - progress) * (1 - progress)


def ease_out_cubic(progress):
    """
    三次缓动函数
    
    Args:
        progress: 0.0 - 1.0
    
    Returns:
        缓动后的值
    """
    return 1 - pow(1 - progress, 3)
