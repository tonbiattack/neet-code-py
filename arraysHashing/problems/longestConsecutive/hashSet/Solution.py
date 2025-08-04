from collections import defaultdict
from typing import List

#問題:
# 整数のリストから、連続する整数の最長シーケンスの長さを求める問題です。
# 例えば、[2,20,4,10,3,4,5] の場合、連続するシーケンスは [2, 3, 4, 5] で長さは4です。
# 解法:
# 辞書を使って、各整数の連続シーケンスの長さを管理します。
# 各整数をキーに、その整数を含む連続シーケンスの長さを値として保存します。
# 解説:
# この解法では、まずすべての要素をセットに格納し、重複を排除します。
# その後、各要素について、その要素が連続するシーケンスの始まりであるかを確認します。
# もし始まりであれば、その要素から連続する数をカウントし、最長のものを更新します。
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        longest = 0

        for num in numSet:
            if (num - 1) not in numSet:
                length = 1
                while (num + length) in numSet:
                    length += 1
                longest = max(length, longest)
        return longest

# 呼び出し箇所
solution = Solution()

# テストケース1: [2,20,4,10,3,4,5]
# 与えられた配列に含まれる要素のうち、連続するシーケンス [2, 3, 4, 5] が最長で長さ4
print(solution.longestConsecutive([2,20,4,10,3,4,5]))  # 出力: 4

# テストケース2: [0,3,2,5,4,6,1,1]
# 与えられた配列に含まれる要素のうち、連続するシーケンス [0, 1, 2, 3, 4, 5, 6] が最長で長さ7
print(solution.longestConsecutive([0,3,2,5,4,6,1,1]))  # 出力: 7
