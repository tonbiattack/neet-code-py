from typing import List

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for i in range(len(numbers)):
            for j in range(i + 1, len(numbers)):
                if numbers[i] + numbers[j] == target:
                    return [i + 1, j + 1]
        return []

# 呼び出し箇所の例
solution = Solution()
print(solution.twoSum([2, 7, 11, 15], 9))  # 出力: [1, 2]
print(solution.twoSum([1, 2, 3, 4, 5], 6))  # 出力: [2, 5]