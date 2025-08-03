from typing import List  # List 型をインポートし、型ヒントとして使用できるようにする

# ソリューションクラスの定義
class Solution:
    # 関数 topKFrequent の定義。nums は整数のリスト、k は整数で、戻り値も整数リスト型
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # 出現回数を記録するための空の辞書を初期化
        count = {}
        # 各要素の出現回数を数えるループ
        for num in nums:
            # 辞書の get メソッドを使い、既にある場合は +1、無ければ初期値 0 に 1 を加算
            count[num] = 1 + count.get(num, 0)

        # 出現頻度と要素のペアを保持するリストを初期化
        arr = []
        # 辞書の各項目について、要素とその出現回数をペアとしてリストに追加
        for num, cnt in count.items():
            # [出現回数, 要素] の形でリストに追加
            arr.append([cnt, num])
        # 出現回数を基準に昇順でソート。頻度が高いものがリストの最後に来る
        arr.sort()

        # 結果用のリストを初期化
        res = []
        # 上位 k 個の頻度の高い要素を取得するループ
        while len(res) < k:
            # pop メソッドでリストの最後の要素（最も頻度が高いもの）を取得し、要素だけを追加
            res.append(arr.pop()[1])
        
        # 最終的な結果のリストを返す
        return res

# Solution クラスのインスタンス化
solution = Solution()

# Example 1
nums1 = [1, 2, 2, 3, 3, 3]  # 入力リスト
k1 = 2  # 取得する頻度の高い要素の数
print(solution.topKFrequent(nums1, k1))  # 出力例: [2, 3]

# Example 2
nums2 = [7, 7]  # 入力リスト
k2 = 1  # 取得する頻度の高い要素の数
print(solution.topKFrequent(nums2, k2))  # 出力例: [7]
