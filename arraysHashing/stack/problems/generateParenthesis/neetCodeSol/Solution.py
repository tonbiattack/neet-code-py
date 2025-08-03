from typing import List  # List型を使用するために必要なインポート

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # スタックを使って一時的に括弧を保存する
        stack = []
        # 結果を格納するためのリスト
        res = []

        # バックトラッキングを行う再帰関数
        def backtrack(openN, closedN):
            # ベースケース: 開いた括弧と閉じた括弧がnに達した場合
            if openN == closedN == n:
                res.append("".join(stack))  # スタックに蓄積された括弧を結合して結果リストに追加
                return

            # 開き括弧を追加できるかチェック
            if openN < n:
                stack.append("(")  # スタックに "(" を追加
                backtrack(openN + 1, closedN)  # 開いた括弧のカウントを増やして再帰
                stack.pop()  # 再帰から戻ったら括弧を削除して元の状態に戻す

            # 閉じ括弧を追加できるかチェック
            if closedN < openN:
                stack.append(")")  # スタックに ")" を追加
                backtrack(openN, closedN + 1)  # 閉じた括弧のカウントを増やして再帰
                stack.pop()  # 再帰から戻ったら括弧を削除して元の状態に戻す

        # 初期のバックトラッキング呼び出し、開き括弧と閉じ括弧の数は0からスタート
        backtrack(0, 0)

        # 結果リストを返す
        return res

# ソリューションのインスタンスを作成
solution = Solution()

# 引数nを指定して関数を呼び出す
n = 3
result = solution.generateParenthesis(n)

# 結果を出力
print(result)  # 出力例: ["((()))", "(()())", "(())()", "()(())", "()()()"]
