from typing import List

# 問題:
# 整数のリストが与えられたとき、2つの数の和が特定のターゲット値になるインデックスを返す問題です。
# 例えば、[2, 7, 11, 15] とターゲット9の場合、2と7のインデックス1と2を返します。
# 解法:
# 2つのポインタを使用して、リストの両端から中央に向かって探索します。
# リストはソートされている前提で、左ポインタが指す値と右ポインタが指す値の和を計算し、
# ターゲットと比較します。和がターゲットより大きい場合は右ポインタを左に移動し、
# 小さい場合は左ポインタを右に移動します。和がターゲットと等しい場合は、インデックスを返します。
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l, r = 0, len(numbers) - 1

        while l < r:
            curSum = numbers[l] + numbers[r]

            if curSum > target:
                r -= 1
            elif curSum < target:
                l += 1
            else:
                return [l + 1, r + 1]
        return []

# 呼び出し箇所の例
solution = Solution()
print(solution.twoSum([2, 7, 11, 15], 9))  # 出力: [1, 2]
print(solution.twoSum([1, 2, 3, 4, 5], 6))  # 出力: [2, 5]