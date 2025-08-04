# 解法:
# 文字列が回文かどうかを判定する問題です。
# 回文とは、前から読んでも後ろから読んでも同じ文字列のことです。
# アルファベットと数字のみを対象とし、大文字小文字は区別しません。
# 2つのポインタを使って、文字列の両端から中央に向かって比較します。

#問題:
# ポインタが交差するまで、左側のポインタは右へ、右側のポインタは左へ移動し、
# アルファベットまたは数字でない文字はスキップします。
# 比較する際は、大文字小文字を区別せずに比較します。
class Solution:
    def isPalindrome(self, s: str) -> bool:
        newStr = ''
        for c in s:
            if c.isalnum():
                newStr += c.lower()
        return newStr == newStr[::-1]

# 呼び出し箇所の例
solution = Solution()
print(solution.isPalindrome("Was it a car or a cat I saw?"))  # 出力: True
print(solution.isPalindrome("tab a cat"))                    # 出力: False
