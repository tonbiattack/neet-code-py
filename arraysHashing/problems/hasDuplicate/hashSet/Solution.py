from typing import List


class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False
    
# 呼び出し
sol = Solution()
print(sol.hasDuplicate([1, 2, 3, 4]))  # 出力: False
print(sol.hasDuplicate([1, 2, 3, 1]))  # 出力: True