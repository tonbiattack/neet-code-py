# typing モジュールから List 型をインポート
# List[int] は、整数のリストを引数または戻り値の型として指定するためのもの
from typing import List

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = set()
        nums.sort()
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                for k in range(j + 1, len(nums)):
                    if nums[i] + nums[j] + nums[k] == 0:
                        tmp = [nums[i], nums[j], nums[k]]
                        res.add(tuple(tmp))
        return [list(i) for i in res]

"""
===============================================================================
実行例とステップバイステップ解説
===============================================================================

【入力】nums = [-1, 0, 1, 2, -1, -4]

【ステップ1】ソート
nums = [-4, -1, -1, 0, 1, 2]

【ステップ2】メインループでの処理

i=0, a=-4:
  l=1(-1), r=5(2): -4 + (-1) + 2 = -3 < 0 → l++
  l=2(-1), r=5(2): -4 + (-1) + 2 = -3 < 0 → l++  
  l=3(0), r=5(2): -4 + 0 + 2 = -2 < 0 → l++
  l=4(1), r=5(2): -4 + 1 + 2 = -1 < 0 → l++
  l >= r なので終了

i=1, a=-1:
  l=2(-1), r=5(2): -1 + (-1) + 2 = 0 → 解発見！[-1, -1, 2]
  l=3, r=4に移動
  l=3(0), r=4(1): -1 + 0 + 1 = 0 → 解発見！[-1, 0, 1]
  l=4, r=3に移動、l >= r なので終了

i=2, a=-1: 前の要素と同じなのでスキップ

i=3, a=0: 
  a > 0ではないが、残りの処理で解は見つからない

【最終結果】[[-1, -1, 2], [-1, 0, 1]]
"""

# 実行例とテスト
if __name__ == "__main__":
    # テストケース1: 基本的な例
    nums1 = [-1, 0, 1, 2, -1, -4]
    solution = Solution()
    result1 = solution.threeSum(nums1)
    print(f"入力: {nums1}")
    print(f"出力: {result1}")  # [[-1, -1, 2], [-1, 0, 1]]
    print()

    # テストケース2: 重複が多い例
    nums2 = [0, 0, 0]
    result2 = solution.threeSum(nums2)
    print(f"入力: {nums2}")
    print(f"出力: {result2}")  # [[0, 0, 0]]
    print()

    # テストケース3: 解が存在しない例
    nums3 = [1, 2, 3]
    result3 = solution.threeSum(nums3)
    print(f"入力: {nums3}")
    print(f"出力: {result3}")  # []
