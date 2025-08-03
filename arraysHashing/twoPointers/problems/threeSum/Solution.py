# typing モジュールから List 型をインポート
# List[int] は、整数のリストを引数または戻り値の型として指定するためのもの
from typing import List

# Solution クラスの定義。ここでは threeSum というメソッドを含む。
class Solution:
    # threeSum メソッドの定義。引数 nums は List[int] 型、戻り値は List[List[int]] 型であることを指定。
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # 結果を格納するための空のリストを初期化。ここに合計が 0 になる3つ組を格納する。
        res = []
        
        # `nums` リストを昇順にソート。sorted() 関数を使わずに、in-place でソートするため sort() メソッドを使用。
        nums.sort()
        
        # `nums` の各要素を一つずつ確認するための for ループ。
        # enumerate() は、リストの要素とそのインデックスを同時に取得するために使われる。
        for i, a in enumerate(nums):
            # 基準とする値 `a` が 0 より大きい場合、以降の値も全て正なので、以降の探索を打ち切る。
            if a > 0:
                break
            
            # `a` が直前の要素と同じであれば、重複した組み合わせになるため、この反復をスキップ。
            # i > 0 はインデックスが最初の要素でないことを確認し、a == nums[i - 1] で重複を確認する。
            if i > 0 and a == nums[i - 1]:
                continue
            
            # 2つのポインタ l と r を設定。
            # l は基準値の次の要素、r はリストの最後の要素を指す。
            l, r = i + 1, len(nums) - 1
            
            # l が r よりも小さい限り while ループを続行する。
            while l < r:
                # 現在の3つの要素の合計を計算。a, nums[l], nums[r] の合計を threeSum に格納。
                threeSum = a + nums[l] + nums[r]
                
                # 合計が 0 より大きい場合、合計を減らすために右ポインタ r を 1 減らす（右に移動）。
                if threeSum > 0:
                    r -= 1
                # 合計が 0 より小さい場合、合計を増やすために左ポインタ l を 1 増やす（左に移動）。
                elif threeSum < 0:
                    l += 1
                # 合計が 0 の場合、結果リスト res に現在のトリプレット [a, nums[l], nums[r]] を追加。
                else:
                    res.append([a, nums[l], nums[r]])
                    
                    # 次の要素が同じ場合に備え、重複を避けるためにポインタを進める。
                    # l と r の両方を進め、次の異なる値を確認する。
                    l += 1
                    r -= 1
                    
                    # 左ポインタが r より小さく、次の値が重複する場合は l を進めて異なる値を指すまでスキップする。
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
        
        # 最終的に見つかったすべてのトリプレットを返す。
        return res


# リストを与え、0に合計がなる組み合わせを求める
nums = [-1, 0, 1, 2, -1, -4]
solution = Solution()
result = solution.threeSum(nums)

# 結果を出力
print(result)  # => [[-1, -1, 2], [-1, 0, 1]]
