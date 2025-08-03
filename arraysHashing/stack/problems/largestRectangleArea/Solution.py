from typing import List


class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # 最大の面積を保持する変数
        maxArea = 0
        # スタックを使ってインデックスと高さを記録
        stack = []  # 格納する形式は (index, height)

        # heightsの各バーをループで処理
        for i, h in enumerate(heights):
            # 現在のバーの開始位置を保持
            start = i
            # スタックの最上部の高さが現在のバーの高さよりも大きい場合
            # スタックをポップし、長方形の面積を計算
            while stack and stack[-1][1] > h:
                index, height = stack.pop()
                # 最大面積を更新
                maxArea = max(maxArea, height * (i - index))
                # 現在のバーの開始位置を更新
                start = index
            # 現在のバーをスタックに追加
            stack.append((start, h))

        # 残ったスタックを処理
        # 全てのバーを走査した後も、スタックにバーが残っている場合、
        # そのバーは右側にそれ以上の小さいバーが存在しない、つまり
        # 全体の右端（heights の長さ）まで続く長方形を形成できることを意味します。
        # したがって、これらのバーについても最大の面積を更新する必要があります。
        #         なぜ残りのスタックを処理するのか
        # スタックに残っているバーは、ループ内の処理ではその右側に小さいバーがなかったために取り出されなかったものです。
        # これらのバーに対して、右端（配列の終わり）までがそのバーの長方形の「幅」となります。
        # したがって、これらのバーを処理しないと、右側に広がる可能な最大の長方形が無視されてしまい、正しい最大面積が計算されません。
        for i, h in stack:
            maxArea = max(maxArea, h * (len(heights) - i))

        return maxArea


# 入力のヒストグラムのバーの高さをリスト形式で指定
heights = [7, 1, 7, 2, 2, 4]
solution = Solution()
result = solution.largestRectangleArea(heights)

# 結果を表示
print(result)  # 出力は8
