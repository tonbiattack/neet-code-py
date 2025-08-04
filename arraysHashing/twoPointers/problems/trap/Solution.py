from typing import List

"""
===============================================        # 溜まる水の総量を記録
        res = 0

        # 【メインループ】左右のポインタが交差するまで続行
        while l < r:
            
            # 【核心的なロジック】どちら側を処理するかの判定
            # より低い最大値を持つ側を処理する
            # 
            # 【なぜこの判定が正しいのか？】
            # 水が溜まる量は min(左側最大, 右側最大) - 現在高さ で決まる
            # より低い最大値を持つ側では、その値が確実にmin値になる
            # よって、反対側の値を知らなくても正確な計算ができる
            
            if leftMax < rightMax:
                # 【左側処理】leftMax < rightMax の場合
                # min(leftMax, rightMax) = leftMax が確定
                
                # 左ポインタを内側に移動
                l += 1
                
                # 左側の最大高さを更新
                # 新しい位置が過去最大より高ければ更新、そうでなければ維持
                leftMax = max(leftMax, height[l])
                
                # 【水量計算】
                # この位置で溜まる水 = leftMax - height[l]
                # leftMax >= height[l] なので、必ず0以上になる
                # 
                # 【具体例】height[l] = 1, leftMax = 3 の場合
                # 溜まる水 = 3 - 1 = 2 単位
                res += leftMax - height[l]
                
            else:
                # 【右側処理】leftMax >= rightMax の場合
                # min(leftMax, rightMax) = rightMax が確定
                
                # 右ポインタを内側に移動
                r -= 1
                
                # 右側の最大高さを更新
                rightMax = max(rightMax, height[r])
                
                # 【水量計算】
                # この位置で溜まる水 = rightMax - height[r]
                res += rightMax - height[r]============
Trapping Rain Water (雨水トラップ) 問題の詳細解説
===============================================================================

【問題概要】
非負整数の配列 height が与えられ、各要素は棒の高さを表します。
雨が降った後、この棒の間に溜まる水の総量を計算する問題です。

【視覚的イメージ】
height = [0,2,0,3,1,0,1,3,2,1] の場合：

高さ  棒の配置と溜まる水
 3 |   ■   ■ ■ ■
 2 | ■ ■ ■ ■ ■ ■ ■
 1 | ■ ■ ■ ■ ■ ■ ■ ■ ■
 0 +---+---+---+---+---+---+---+---+---+---
   0   1   2   3   4   5   6   7   8   9

水が溜まる部分（～で表現）:
 3 |   ■ ~ ■ ■ ■
 2 | ■ ■ ~ ■ ■ ~ ■ ■
 1 | ■ ■ ~ ■ ■ ~ ■ ■ ■ ■
 0 +---+---+---+---+---+---+---+---+---+---

溜まる水の計算:
- インデックス2: min(2,3) - 0 = 2
- インデックス4: min(3,3) - 1 = 2  
- インデックス5: min(3,3) - 0 = 3
- インデックス6: min(3,3) - 1 = 2
合計: 2 + 2 + 3 + 2 = 9

【核心的なアイデア】
各位置で溜まる水の量 = min(左側の最大高さ, 右側の最大高さ) - 現在の高さ

【解法比較】
1. ブルートフォース: O(n²) - 各位置で左右の最大値を毎回計算
2. 配列使用: O(n) - 事前に左右の最大値配列を作成
3. Two Pointer: O(n) - 空間効率的な解法（今回実装）

【Two Pointer解法の利点】
- 時間計算量: O(n)
- 空間計算量: O(1)
- 一度のパスで解決
"""

class Solution:
    def trap(self, height: List[int]) -> int:
        """
        Two Pointer技法を使用して雨水の総量を計算
        
        Args:
            height: 各インデックスでの棒の高さを表すリスト
            
        Returns:
            溜まる雨水の総量
            
        Example:
            height = [0,2,0,3,1,0,1,3,2,1]
            return 9
        """
        
        # 【エッジケース処理】
        # 配列が空または要素が1つ以下の場合、水は溜まらない
        if not height:
            return 0

        # 【Two Pointer初期化】
        # l: 左ポインタ（配列の最初から開始）
        # r: 右ポインタ（配列の最後から開始）
        l, r = 0, len(height) - 1
        
        # 【最大高さ追跡変数】
        # leftMax: 左ポインタより左側で見つかった最大高さ
        # rightMax: 右ポインタより右側で見つかった最大高さ
        leftMax, rightMax = height[l], height[r]
        
        # 溜まる水の総量を記録
        res = 0

        # 左右のポインタが重なるまでループ
        while l < r:
            # 左側の最大高さが右側より小さい場合
            if leftMax < rightMax:
                # 左ポインタを右に移動
                l += 1
                # 新しい左側の最大高さを更新
                leftMax = max(leftMax, height[l])
                # 溜まる水の量を加算
                res += leftMax - height[l]
            else:
                # 右ポインタを左に移動
                r -= 1
                # 新しい右側の最大高さを更新
                rightMax = max(rightMax, height[r])
                # 【水量計算】
                # この位置で溜まる水 = rightMax - height[r]
                res += rightMax - height[r]

        # 最終的に計算された水の総量を返す
        return res


"""
===============================================================================
アルゴリズムの詳細解説と実行例
===============================================================================

【Two Pointerアルゴリズムの核心】
1. 各位置で溜まる水 = min(左側最大, 右側最大) - 現在高さ
2. より低い最大値を持つ側を処理すれば、min値が確定する
3. そのため、反対側の詳細を知らなくても正確な計算が可能

【ステップバイステップ実行例】
height = [0,2,0,3,1,0,1,3,2,1]

初期状態:
l=0, r=9, leftMax=0, rightMax=1, res=0

ステップ1: leftMax(0) < rightMax(1)
→ 左側処理: l=1, leftMax=max(0,2)=2, res += 2-2 = 0

ステップ2: leftMax(2) > rightMax(1)  
→ 右側処理: r=8, rightMax=max(1,2)=2, res += 2-2 = 0

ステップ3: leftMax(2) = rightMax(2)
→ 右側処理: r=7, rightMax=max(2,3)=3, res += 3-3 = 0

ステップ4: leftMax(2) < rightMax(3)
→ 左側処理: l=2, leftMax=max(2,0)=2, res += 2-0 = 2

ステップ5: leftMax(2) < rightMax(3)
→ 左側処理: l=3, leftMax=max(2,3)=3, res += 3-3 = 2

ステップ6: leftMax(3) = rightMax(3)
→ 右側処理: r=6, rightMax=max(3,1)=3, res += 3-1 = 4

ステップ7: leftMax(3) = rightMax(3)
→ 右側処理: r=5, rightMax=max(3,0)=3, res += 3-0 = 7

ステップ8: leftMax(3) = rightMax(3)
→ 右側処理: r=4, rightMax=max(3,1)=3, res += 3-1 = 9

ステップ9: l=3, r=4 で l < r が成立しなくなり終了

最終結果: 9

【なぜこのアルゴリズムが正しいか】
- より低い最大値側を処理することで、min(左側最大, 右側最大)が確定
- 水は必ず両側の最大値の低い方まで溜まる
- 各位置を一度だけ処理するため、O(n)で効率的
"""

# 実行例とテスト
if __name__ == "__main__":
    solution = Solution()
    
    # テストケース1: 基本的な例
    height1 = [0,2,0,3,1,0,1,3,2,1]
    result1 = solution.trap(height1)
    print(f"入力: {height1}")
    print(f"出力: {result1}")  # 9
    print("解説: インデックス2,4,5,6で水が溜まり、合計9単位")
    print()

    # テストケース2: 単調増加（水が溜まらない）
    height2 = [1,2,3,4,5]
    result2 = solution.trap(height2)
    print(f"入力: {height2}")
    print(f"出力: {result2}")  # 0
    print("解説: 単調増加のため水は溜まらない")
    print()

    # テストケース3: 単調減少（水が溜まらない）
    height3 = [5,4,3,2,1]
    result3 = solution.trap(height3)
    print(f"入力: {height3}")
    print(f"出力: {result3}")  # 0
    print("解説: 単調減少のため水は溜まらない")
    print()

    # テストケース4: 山型
    height4 = [3,0,2,0,4]
    result4 = solution.trap(height4)
    print(f"入力: {height4}")
    print(f"出力: {result4}")  # 10
    print("解説: インデックス1,3で水が溜まり、合計10単位")
    print(f"  インデックス1: min(3,4) - 0 = 3")
    print(f"  インデックス2: min(3,4) - 2 = 1") 
    print(f"  インデックス3: min(3,4) - 0 = 3")
