from typing import List  # 型アノテーションのためにListをインポート

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # 結果を格納するリストを0で初期化（各日の結果が入る）
        res = [0] * len(temperatures)  
        # スタックを使って「現在の気温」と「その日のインデックス」を格納する
        stack = []  # スタックは [temp, index] のペアを保持します

        # 各気温をそのインデックスと共に繰り返し処理します
        for i, t in enumerate(temperatures):
            # スタックに気温があり、現在の気温がスタックの最後の要素（過去の気温）よりも高い場合
            while stack and t > stack[-1][0]:
                # スタックから最後の要素を取り出す
                stackT, stackInd = stack.pop()
                # 結果リストの該当インデックスに「現在の日 - スタックから取り出した日のインデックス」を代入
                res[stackInd] = i - stackInd
            # 現在の気温とその日のインデックスをスタックに追加
            stack.append((t, i))
        
        # 結果を返す
        return res

# 呼び出し箇所の作成
if __name__ == "__main__":
    # Solutionクラスのインスタンスを作成
    sol = Solution()
    
    # サンプルの入力例1
    temperatures1 = [30, 38, 30, 36, 35, 40, 28]
    # 結果の出力
    print(sol.dailyTemperatures(temperatures1))  # 出力：[1, 4, 1, 2, 1, 0, 0]

    # サンプルの入力例2
    temperatures2 = [22, 21, 20]
    # 結果の出力
    print(sol.dailyTemperatures(temperatures2))  # 出力：[0, 0, 0]
