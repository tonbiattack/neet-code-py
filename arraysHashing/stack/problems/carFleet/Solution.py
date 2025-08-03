from typing import List

class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # 各車の位置(position)と速度(speed)をペアにして、新しいリスト `pair` を作成する。
        # 例えば、position = [1, 4]、speed = [3, 2] の場合、pair は [(1, 3), (4, 2)] になる。
        # `zip` は対応する要素をペアにするために使用。
        pair = [(p, s) for p, s in zip(position, speed)]
        
        # `pair` を降順でソートする。降順とは位置が大きい順、つまり目的地に近い車から順に並べること。
        # 車が目的地に近い順で並べることで、スタックで後ろの車が前の車に追いつくかどうかを確認しやすくする。
        pair.sort(reverse=True)  # 位置で降順にソート（目的地に近い車から遠い車に向かって）

        # `stack` は車の到達時間を管理するためのリストとして使用。
        # `stack` に格納する要素は、各車が目的地に到達するまでにかかる時間（到達時間）。
        stack = []
        
        # `pair` の各車について、目的地に到達するまでにかかる時間を計算して `stack` に格納する。
        for p, s in pair:  # 位置が高い順に確認（目的地に近い車から順に処理）
            # 現在の車が目的地に到達するための時間を計算
            # 時間 = (目的地までの距離) / (速度)
            time_to_target = (target - p) / s
            stack.append(time_to_target)  # 計算した到達時間をスタックに追加
            
            # スタックの最後の2つの到達時間を比較する。
            # もし、直前の車（スタックの末尾）よりも現在の車が遅いか同じ速度であれば、現在の車は前の車に追いつくため、フリートとしてまとめる。
            # `stack[-1]` は現在の車の到達時間、`stack[-2]` は前の車の到達時間。
            if len(stack) >= 2 and stack[-1] <= stack[-2]:  # 現在の車が前の車に追いついた場合
                stack.pop()  # 現在の車をフリートに統合（スタックから現在の到達時間を削除）

        # スタックに残っている要素の数が、目的地に到達するフリートの数。
        # つまり、フリートの数としてスタックの長さを返す。
        return len(stack)  # フリートの数を返す


# テスト例
solution = Solution()
print(solution.carFleet(10, [1, 4], [3, 2]))  # 出力: 1 -> 車同士が目的地に向かう途中でフリートを形成するため、1つのフリートが到着。
print(solution.carFleet(10, [4, 1, 0, 7], [2, 2, 1, 1]))  # 出力: 3 -> 3つのフリートが目的地に到着。
