from typing import List  # List型を使用するために必要なインポート

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        def dfs(left, right, s):
            if len(s) == n * 2:
                res.append(s)
                return 

            if left < n:
                dfs(left + 1, right, s + '(')

            if right < left:
                dfs(left, right + 1, s + ')')

        res = []
        dfs(0, 0, '')
        return res

# ソリューションのインスタンスを作成
solution = Solution()

# 引数nを指定して関数を呼び出す
n = 3
result = solution.generateParenthesis(n)

# 結果を出力
print(result)  # 出力例: ["((()))", "(()())", "(())()", "()(())", "()()()"]
