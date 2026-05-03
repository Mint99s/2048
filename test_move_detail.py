# -*- coding: utf-8 -*-
"""
详细测试移动逻辑
"""

import sys
sys.path.insert(0, 'f:\\2048')

from board import Board


def test_compress_and_merge():
    """测试压缩和合并"""
    print("=" * 50)
    print("详细测试 _compress_row_left 和 _merge_row_left")
    print("=" * 50)
    
    board = Board()
    
    # 测试用例
    test_cases = [
        ([2, 0, 2, 0], "测试1: [2, 0, 2, 0]"),
        ([4, 4, 0, 0], "测试2: [4, 4, 0, 0]"),
        ([2, 2, 2, 2], "测试3: [2, 2, 2, 2]"),
        ([0, 0, 0, 0], "测试4: [0, 0, 0, 0]"),
        ([2, 4, 2, 4], "测试5: [2, 4, 2, 4] (无合并)"),
    ]
    
    for row, description in test_cases:
        print(f"\n{description}")
        print(f"  原始: {row}")
        
        # 测试压缩
        compressed, moved = board._compress_row_left(row.copy())
        print(f"  压缩后: {compressed}, 是否移动: {moved}")
        
        # 测试合并
        merged, merged_flag, score, positions = board._merge_row_left(compressed.copy())
        print(f"  合并后: {merged}, 是否合并: {merged_flag}, 分数: {score}")
        
        # 测试完整的 _move_left
        result, moved2, merged2, score2, anims = board._move_left(row.copy())
        print(f"  _move_left结果: {result}")
        print(f"  动画: {anims}")


def test_full_move_without_add():
    """测试完整移动但不添加新方块"""
    print("\n" + "=" * 50)
    print("测试完整 move 逻辑 (禁用 add_random_tile)")
    print("=" * 50)
    
    # 创建一个临时修改的 Board 类来测试
    class TestBoard(Board):
        def add_random_tile(self):
            print("  [跳过] add_random_tile 被调用")
            return None
    
    board = TestBoard()
    board.grid = [
        [2, 0, 2, 0],
        [4, 4, 0, 0],
        [2, 2, 2, 2],
        [0, 0, 0, 0]
    ]
    
    print("\n移动前:")
    for i, row in enumerate(board.grid):
        print(f"  行{i}: {row}")
    
    # 保存原始网格用于比较
    original = [r[:] for r in board.grid]
    
    moved, score = board.move('left')
    
    print(f"\n移动后 (是否移动: {moved}, 分数: {score}):")
    for i, row in enumerate(board.grid):
        print(f"  行{i}: {row}")
        if row != original[i]:
            print(f"    变化: {original[i]} -> {row}")


if __name__ == "__main__":
    test_compress_and_merge()
    test_full_move_without_add()
