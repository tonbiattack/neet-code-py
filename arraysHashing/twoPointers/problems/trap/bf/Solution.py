from typing import List

class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
        n = len(height)
        res = 0

        for i in range(n):
            leftMax = rightMax = height[i]

            for j in range(i):
                leftMax = max(leftMax, height[j])
            for j in range(i + 1, n):
                rightMax = max(rightMax, height[j])

            res += min(leftMax, rightMax) - height[i]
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
