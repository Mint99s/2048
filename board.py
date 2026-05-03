# -*- coding: utf-8 -*-
"""
棋盘类
管理游戏逻辑、移动、合并、判定
"""

import random
import copy
from config import GRID_SIZE, TARGET_SCORE, START_CELLS


class Board:
    """2048游戏棋盘类"""
    
    def __init__(self):
        """初始化棋盘"""
        # 4x4网格，0表示空
        self.grid = [[0] * GRID_SIZE for _ in range(GRID_SIZE)]
        self.score = 0
        self.high_score = 0
        self.history = []  # 用于撤销
        self.history_scores = []
        self.game_over = False
        self.won = False
        self.keep_playing = False  # 达到2048后继续游戏
        
        # 动画相关数据
        self.animations = []  # 移动动画列表
        self.new_tiles = []   # 新生成的方块
        self.merged_tiles = []  # 合并的方块
        self.animating = False
        
        # 初始化
        self.load_high_score()
        self.reset()
    
    def reset(self):
        """重置游戏"""
        self.grid = [[0] * GRID_SIZE for _ in range(GRID_SIZE)]
        self.score = 0
        self.game_over = False
        self.won = False
        self.keep_playing = False
        self.history = []
        self.history_scores = []
        self.clear_animations()
        
        # 随机生成初始方块
        for _ in range(START_CELLS):
            self.add_random_tile()
    
    def clear_animations(self):
        """清除动画数据"""
        self.animations = []
        self.new_tiles = []
        self.merged_tiles = []
        self.animating = False
    
    def save_state(self):
        """保存当前状态用于撤销"""
        # 深拷贝网格
        self.history.append(copy.deepcopy(self.grid))
        self.history_scores.append(self.score)
        # 只保留最近的状态
        if len(self.history) > 10:
            self.history.pop(0)
            self.history_scores.pop(0)
    
    def undo(self):
        """撤销一步"""
        if self.history:
            self.grid = self.history.pop()
            self.score = self.history_scores.pop()
            self.game_over = False
            self.clear_animations()
            return True
        return False
    
    def has_empty_cells(self):
        """检查是否有空单元格"""
        for row in self.grid:
            if 0 in row:
                return True
        return False
    
    def get_empty_cells(self):
        """获取所有空单元格的坐标"""
        empty = []
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE):
                if self.grid[i][j] == 0:
                    empty.append((i, j))
        return empty
    
    def add_random_tile(self):
        """在随机空位置添加新方块 (90%概率2, 10%概率4)"""
        empty = self.get_empty_cells()
        if empty:
            row, col = random.choice(empty)
            value = 2 if random.random() < 0.9 else 4
            self.grid[row][col] = value
            # 记录新方块用于动画
            self.new_tiles.append((row, col, value))
            return (row, col)
        return None
    
    def can_move(self):
        """检查是否可以移动（游戏是否结束）"""
        # 有空单元格
        if self.has_empty_cells():
            return True
        
        # 检查水平相邻
        for i in range(GRID_SIZE):
            for j in range(GRID_SIZE - 1):
                if self.grid[i][j] == self.grid[i][j + 1]:
                    return True
        
        # 检查垂直相邻
        for j in range(GRID_SIZE):
            for i in range(GRID_SIZE - 1):
                if self.grid[i][j] == self.grid[i + 1][j]:
                    return True
        
        return False
    
    def check_win(self):
        """检查是否达到2048"""
        if self.keep_playing:
            return False
        for row in self.grid:
            if TARGET_SCORE in row:
                self.won = True
                return True
        return False
    
    def check_game_over(self):
        """检查游戏是否结束"""
        if not self.can_move():
            self.game_over = True
            return True
        return False
    
    def _compress_row_left(self, row):
        """
        将一行向左压缩（移除空格）
        返回压缩后的行和是否有移动
        """
        new_row = [x for x in row if x != 0]
        padding = [0] * (GRID_SIZE - len(new_row))
        compressed = new_row + padding
        return compressed, row != compressed
    
    def _merge_row_left(self, row):
        """
        向左合并一行中相同的数字
        返回合并后的行、是否有合并、增加的分数
        """
        score_added = 0
        merged = False
        merged_positions = []
        
        for i in range(GRID_SIZE - 1):
            if row[i] != 0 and row[i] == row[i + 1]:
                row[i] *= 2
                score_added += row[i]
                row[i + 1] = 0
                merged = True
                merged_positions.append(i)
        
        # 再次压缩
        row = [x for x in row if x != 0]
        padding = [0] * (GRID_SIZE - len(row))
        row = row + padding
        
        return row, merged, score_added, merged_positions
    
    def _move_left(self, row):
        """
        向左移动一行
        返回 (新行, 是否移动, 是否合并, 增加的分数, 移动轨迹)
        """
        # 记录移动轨迹：原列 -> 新列 (用于动画)
        movement = []
        
        # 第一步：压缩
        compressed, moved = self._compress_row_left(row)
        
        # 记录压缩后的位置
        temp_pos = {}
        new_col = 0
        for old_col in range(GRID_SIZE):
            if row[old_col] != 0:
                temp_pos[old_col] = new_col
                new_col += 1
        
        # 第二步：合并
        merged_row, merged, score_added, merge_positions = self._merge_row_left(compressed)
        
        # 计算最终移动轨迹
        final_row = [0] * GRID_SIZE
        final_pos = {}
        current_col = 0
        
        # 处理合并的情况
        merged_from = {}  # 目标位置: [来源位置1, 来源位置2]
        
        for i in range(GRID_SIZE - 1):
            if compressed[i] != 0 and compressed[i] == compressed[i + 1]:
                # 找到在temp_pos中的原始列
                cols = [k for k, v in temp_pos.items() if v == i or v == i + 1]
                if len(cols) >= 2:
                    # 记录合并
                    merged_from[current_col] = cols
                    final_row[current_col] = compressed[i] * 2
                    current_col += 1
                    # 跳过下一个
                    i += 1
            elif compressed[i] != 0 and (i == 0 or compressed[i] != compressed[i - 1]):
                cols = [k for k, v in temp_pos.items() if v == i]
                if cols:
                    final_pos[cols[0]] = current_col
                    final_row[current_col] = compressed[i]
                    current_col += 1
        
        # 处理最后一个元素
        if compressed[-1] != 0 and (GRID_SIZE < 2 or compressed[-1] != compressed[-2]):
            cols = [k for k, v in temp_pos.items() if v == GRID_SIZE - 1]
            if cols and cols[0] not in final_pos:
                final_pos[cols[0]] = current_col
                final_row[current_col] = compressed[-1]
        
        # 构建移动动画数据
        animations = []
        for old_col, new_col in final_pos.items():
            if old_col != new_col:
                animations.append({
                    'type': 'move',
                    'from': (0, old_col),
                    'to': (0, new_col),
                    'value': row[old_col]
                })
        
        # 合并动画
        for target_col, source_cols in merged_from.items():
            for old_col in source_cols:
                animations.append({
                    'type': 'merge',
                    'from': (0, old_col),
                    'to': (0, target_col),
                    'value': row[old_col]
                })
        
        return merged_row, moved, merged, score_added, animations
    
    def _reverse_row(self, row):
        """反转一行"""
        return row[::-1]
    
    def _transpose_grid(self, grid):
        """转置网格（行变列）"""
        return [list(col) for col in zip(*grid)]
    
    def move(self, direction):
        """
        根据方向移动整个棋盘
        
        Args:
            direction: 'left', 'right', 'up', 'down'
        
        Returns:
            (moved, score_added): 是否移动，增加的分数
        """
        self.save_state()
        self.clear_animations()
        
        moved = False
        merged = False
        score_added = 0
        
        # 所有行/列的动画
        all_animations = []
        
        if direction == 'left':
            for i in range(GRID_SIZE):
                new_row, row_moved, row_merged, row_score, row_anims = self._move_left(self.grid[i])
                if row_moved or row_merged:
                    moved = moved or row_moved
                    merged = merged or row_merged
                    score_added += row_score
                    self.grid[i] = new_row
                    # 调整动画的行号
                    for anim in row_anims:
                        anim['from'] = (i, anim['from'][1])
                        anim['to'] = (i, anim['to'][1])
                    all_animations.extend(row_anims)
        
        elif direction == 'right':
            for i in range(GRID_SIZE):
                # 反转 -> 左移 -> 反转
                reversed_row = self._reverse_row(self.grid[i])
                new_row, row_moved, row_merged, row_score, row_anims = self._move_left(reversed_row)
                if row_moved or row_merged:
                    moved = moved or row_moved
                    merged = merged or row_merged
                    score_added += row_score
                    self.grid[i] = self._reverse_row(new_row)
                    # 调整动画的列号（反转）
                    for anim in row_anims:
                        from_col = GRID_SIZE - 1 - anim['from'][1]
                        to_col = GRID_SIZE - 1 - anim['to'][1]
                        anim['from'] = (i, from_col)
                        anim['to'] = (i, to_col)
                    all_animations.extend(row_anims)
        
        elif direction == 'up':
            # 转置 -> 左移 -> 转置
            transposed = self._transpose_grid(self.grid)
            for i in range(GRID_SIZE):
                new_row, row_moved, row_merged, row_score, row_anims = self._move_left(transposed[i])
                if row_moved or row_merged:
                    moved = moved or row_moved
                    merged = merged or row_merged
                    score_added += row_score
                    transposed[i] = new_row
                    # 转置动画坐标（交换行列）
                    for anim in row_anims:
                        anim['from'] = (anim['from'][1], i)
                        anim['to'] = (anim['to'][1], i)
                    all_animations.extend(row_anims)
            self.grid = self._transpose_grid(transposed)
        
        elif direction == 'down':
            # 转置 -> 反转 -> 左移 -> 反转 -> 转置
            transposed = self._transpose_grid(self.grid)
            for i in range(GRID_SIZE):
                reversed_row = self._reverse_row(transposed[i])
                new_row, row_moved, row_merged, row_score, row_anims = self._move_left(reversed_row)
                if row_moved or row_merged:
                    moved = moved or row_moved
                    merged = merged or row_merged
                    score_added += row_score
                    transposed[i] = self._reverse_row(new_row)
                    # 调整动画坐标（转置 + 反转）
                    for anim in row_anims:
                        from_row = GRID_SIZE - 1 - anim['from'][1]
                        to_row = GRID_SIZE - 1 - anim['to'][1]
                        anim['from'] = (from_row, i)
                        anim['to'] = (to_row, i)
                    all_animations.extend(row_anims)
            self.grid = self._transpose_grid(transposed)
        
        # 更新分数
        if score_added > 0:
            self.score += score_added
            if self.score > self.high_score:
                self.high_score = self.score
                self.save_high_score()
        
        # 保存动画数据
        if moved or merged:
            self.animations = all_animations
            self.animating = True
            # 添加新方块
            self.add_random_tile()
            # 检查游戏状态
            self.check_win()
            self.check_game_over()
        
        return moved or merged, score_added
    
    def save_high_score(self):
        """保存最高分到文件"""
        try:
            with open('highscore.txt', 'w', encoding='utf-8') as f:
                f.write(str(self.high_score))
        except:
            pass
    
    def load_high_score(self):
        """从文件加载最高分"""
        try:
            with open('highscore.txt', 'r', encoding='utf-8') as f:
                content = f.read().strip()
                if content.isdigit():
                    self.high_score = int(content)
        except:
            self.high_score = 0
    
    def get_grid(self):
        """获取当前网格"""
        return self.grid
    
    def get_score(self):
        """获取当前分数"""
        return self.score
    
    def get_high_score(self):
        """获取最高分"""
        return self.high_score
    
    def is_game_over(self):
        """游戏是否结束"""
        return self.game_over
    
    def is_won(self):
        """是否获胜"""
        return self.won
    
    def continue_playing(self):
        """达到2048后继续游戏"""
        self.keep_playing = True
        self.won = False
    
    @property
    def is_animating(self):
        """检查是否正在播放动画（属性方式访问）"""
        return self.animating
