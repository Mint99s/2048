# -*- coding: utf-8 -*-
"""
测试移动逻辑
"""

import sys
sys.path.insert(0, 'f:\\2048')

from board import Board


def print_grid(board):
    """打印棋盘"""
    for row in board.grid:
        print(row)
    print(f"分数: {board.score}")
    print()


def test_left_move():
    """测试向左移动"""
    print("=" * 50)
    print("测试向左移动")
    print("=" * 50)
    
    board = Board()
    # 清空棋盘，设置测试状态
    board.grid = [
        [2, 0, 2, 0],
        [4, 4, 0, 0],
        [2, 2, 2, 2],
        [0, 0, 0, 0]
    ]
    
    print("移动前:")
    print_grid(board)
    
    moved, score = board.move('left')
    
    print("移动后:")
    print_grid(board)
    print(f"是否移动: {moved}, 增加分数: {score}")
    
    # 期望结果
    expected = [
        [4, 0, 0, 0],
        [8, 0, 0, 0],
        [4, 4, 0, 0],
        [0, 0, 0, 0]
    ]
    
    print(f"期望结果: {expected}")
    print(f"测试通过: {board.grid == expected}")
    print()


def test_right_move():
    """测试向右移动"""
    print("=" * 50)
    print("测试向右移动")
    print("=" * 50)
    
    board = Board()
    board.grid = [
        [2, 0, 2, 0],
        [4, 4, 0, 0],
        [2, 2, 2, 2],
        [0, 0, 0, 0]
    ]
    
    print("移动前:")
    print_grid(board)
    
    moved, score = board.move('right')
    
    print("移动后:")
    print_grid(board)
    print(f"是否移动: {moved}, 增加分数: {score}")
    print()


def test_up_move():
    """测试向上移动"""
    print("=" * 50)
    print("测试向上移动")
    print("=" * 50)
    
    board = Board()
    board.grid = [
        [2, 0, 2, 0],
        [2, 4, 0, 4],
        [0, 4, 2, 0],
        [0, 0, 2, 0]
    ]
    
    print("移动前:")
    print_grid(board)
    
    moved, score = board.move('up')
    
    print("移动后:")
    print_grid(board)
    print(f"是否移动: {moved}, 增加分数: {score}")
    print()


def test_down_move():
    """测试向下移动"""
    print("=" * 50)
    print("测试向下移动")
    print("=" * 50)
    
    board = Board()
    board.grid = [
        [2, 0, 2, 0],
        [2, 4, 0, 4],
        [0, 4, 2, 0],
        [0, 0, 2, 0]
    ]
    
    print("移动前:")
    print_grid(board)
    
    moved, score = board.move('down')
    
    print("移动后:")
    print_grid(board)
    print(f"是否移动: {moved}, 增加分数: {score}")
    print()


def test_is_animating_property():
    """测试 is_animating 属性"""
    print("=" * 50)
    print("测试 is_animating 属性")
    print("=" * 50)
    
    board = Board()
    
    print(f"初始状态 - is_animating: {board.is_animating}")
    print(f"初始状态 - animating: {board.animating}")
    
    # 模拟开始动画
    board.animating = True
    print(f"动画中 - is_animating: {board.is_animating}")
    print(f"动画中 - animating: {board.animating}")
    
    # 测试布尔值
    print(f"\n测试布尔值:")
    print(f"not board.is_animating: {not board.is_animating}")
    
    board.animating = False
    print(f"not board.is_animating (动画结束): {not board.is_animating}")
    print()


def main():
    """主测试函数"""
    print("=" * 50)
    print("2048 移动逻辑测试")
    print("=" * 50)
    print()
    
    # 测试 is_animating 属性
    test_is_animating_property()
    
    # 测试各个方向移动
    test_left_move()
    test_right_move()
    test_up_move()
    test_down_move()
    
    print("=" * 50)
    print("测试完成")
    print("=" * 50)


if __name__ == "__main__":
    main()
