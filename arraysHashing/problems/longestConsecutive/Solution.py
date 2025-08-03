from collections import defaultdict
from typing import List

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # `mp` は、各要素をキーに、連続シーケンスの長さを値に持つ辞書
        # defaultdict(int) は、初期値が0である辞書を作成し、未処理の要素の値を自動的に0にする
        mp = defaultdict(int)
        
        # `res` は、最も長い連続シーケンスの長さを記録する変数で、最終的な結果として返す
        res = 0

        # `nums` の各要素 `num` を順に処理していく
        for num in nums:
            # `num` がまだシーケンスの一部として処理されていない場合にのみ処理を行う
            # mp[num] が 0 であれば、`num` は未処理のため条件を満たす
            if not mp[num]:
                # `num` を含む連続シーケンスの長さを計算する
                # `mp[num - 1]` は `num` の左側のシーケンス長、`mp[num + 1]` は右側のシーケンス長
                # 1 を足して、現在の `num` を含むシーケンスの全体の長さを決定
                mp[num] = mp[num - 1] + mp[num + 1] + 1

                # シーケンスの始端（最も左側の要素）の位置に、現在のシーケンス長を設定
                # これにより、シーケンス全体の長さがシーケンスの両端に保存され、他の数値での再計算を避ける
                # 例えば、[1, 2, 3] というシーケンスで `num` が 2 であれば、始端 `1` の位置に `3` を保存
                mp[num - mp[num - 1]] = mp[num]  # シーケンスの始端

                # シーケンスの終端（最も右側の要素）の位置にも同様にシーケンス長を設定
                # 例えば、同じシーケンス [1, 2, 3] で `num` が 2 であれば、終端 `3` の位置に `3` を保存
                mp[num + mp[num + 1]] = mp[num]  # シーケンスの終端

                # `res` を現在の最大シーケンス長で更新
                # `res` が現在のシーケンス長より小さければ、より大きい長さで上書きする
                res = max(res, mp[num])

        # 最終的に、最も長い連続シーケンスの長さ `res` を返す
        return res

# 呼び出し箇所
solution = Solution()

# テストケース1: [2,20,4,10,3,4,5]
# 与えられた配列に含まれる要素のうち、連続するシーケンス [2, 3, 4, 5] が最長で長さ4
print(solution.longestConsecutive([2,20,4,10,3,4,5]))  # 出力: 4

# テストケース2: [0,3,2,5,4,6,1,1]
# 与えられた配列に含まれる要素のうち、連続するシーケンス [0, 1, 2, 3, 4, 5, 6] が最長で長さ7
print(solution.longestConsecutive([0,3,2,5,4,6,1,1]))  # 出力: 7
