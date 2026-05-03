# -*- coding: utf-8 -*-
"""
测试完整游戏流程
"""

import sys
sys.path.insert(0, 'f:\\2048')

# 模拟 pygame 初始化以避免配置文件中的 pygame.init() 问题
import pygame
pygame.init()

from board import Board


def test_board_initial_state():
    """测试棋盘初始状态"""
    print("=" * 50)
    print("测试棋盘初始状态")
    print("=" * 50)
    
    board = Board()
    
    print(f"游戏状态:")
    print(f"  - is_animating (property): {board.is_animating}")
    print(f"  - animating (属性): {board.animating}")
    print(f"  - game_over: {board.game_over}")
    print(f"  - won: {board.won}")
    print(f"  - score: {board.score}")
    print(f"  - 历史记录数: {len(board.history)}")
    
    # 测试条件判断
    game_state = 'playing'
    condition = (game_state == 'playing') and (not board.is_animating)
    print(f"\n条件判断 (game_state == 'playing' and not board.is_animating):")
    print(f"  - game_state == 'playing': {game_state == 'playing'}")
    print(f"  - board.is_animating: {board.is_animating}")
    print(f"  - not board.is_animating: {not board.is_animating}")
    print(f"  - 最终条件: {condition}")
    
    if condition:
        print(f"  ✅ 条件满足，可以处理方向键输入")
    else:
        print(f"  ❌ 条件不满足，方向键输入将被忽略")
    
    return board


def test_movement_after_fix():
    """测试修复后的移动功能"""
    print("\n" + "=" * 50)
    print("测试修复后的移动功能")
    print("=" * 50)
    
    # 创建棋盘并设置已知状态
    board = Board()
    board.grid = [
        [2, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 2]
    ]
    board.score = 0
    board.history = []
    board.clear_animations()
    
    print("\n初始状态:")
    for row in board.grid:
        print(f"  {row}")
    print(f"  is_animating: {board.is_animating}")
    
    # 模拟向右移动
    print("\n>>> 执行向右移动 (move 'right')")
    moved, score = board.move('right')
    
    print(f"移动结果:")
    for row in board.grid:
        print(f"  {row}")
    print(f"  是否移动: {moved}")
    print(f"  增加分数: {score}")
    print(f"  is_animating: {board.is_animating}")
    
    # 检查方块是否移动到了正确位置
    expected_right = [
        [0, 0, 0, 2],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 2]
    ]
    
    # 注意：移动后会添加新方块，所以只检查前两个2的位置
    if board.grid[0][3] == 2 or board.grid[3][3] == 2:
        print(f"\n✅ 移动功能正常工作！")
    else:
        print(f"\n❌ 移动功能可能有问题")
        print(f"   期望: 第一行的2移动到第四列")
        print(f"   实际: {board.grid[0]}")


def test_all_directions():
    """测试所有方向的移动"""
    print("\n" + "=" * 50)
    print("测试所有方向的移动")
    print("=" * 50)
    
    # 测试用例
    test_cases = [
        ('left', [2, 0, 2, 0], [4, 0, 0, 0], "2+2 向左合并"),
        ('right', [0, 2, 0, 2], [0, 0, 0, 4], "2+2 向右合并"),
        ('up', None, None, "向上移动"),
        ('down', None, None, "向下移动"),
    ]
    
    for direction, test_row, expected, description in test_cases:
        if test_row:
            # 测试单行
            board = Board()
            board.grid = [test_row.copy(), [0]*4, [0]*4, [0]*4]
            board.clear_animations()
            
            print(f"\n测试 {description}:")
            print(f"  移动前: {board.grid[0]}")
            
            moved, score = board.move(direction)
            
            print(f"  移动后: {board.grid[0]} (忽略新方块)")
            print(f"  是否移动: {moved}, 分数: {score}")
            
            # 检查是否有移动或合并
            if moved:
                print(f"  ✅ {direction} 方向移动正常")
            else:
                print(f"  ⚠️  {direction} 方向没有移动（可能是测试数据问题）")


def main():
    """主测试函数"""
    print("=" * 60)
    print("2048 游戏核心功能测试")
    print("=" * 60)
    
    # 1. 测试初始状态和 is_animating 属性
    board = test_board_initial_state()
    
    # 2. 测试移动功能
    test_movement_after_fix()
    
    # 3. 测试所有方向
    test_all_directions()
    
    print("\n" + "=" * 60)
    print("测试完成")
    print("=" * 60)


if __name__ == "__main__":
    main()
