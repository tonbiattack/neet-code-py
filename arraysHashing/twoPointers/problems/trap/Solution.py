from typing import List

class Solution:
    def trap(self, height: List[int]) -> int:
        # 配列が空の場合、溜まる水はないため0を返す
        if not height:
            return 0

        # 左右のポインタを初期化
        l, r = 0, len(height) - 1
        # 左右の最大値を初期化（左端と右端の高さ）
        leftMax, rightMax = height[l], height[r]
        # 結果を格納する変数
        res = 0

        # 左右のポインタが重なるまでループ
        while l < r:
            # 左側の最大高さが右側より小さい場合
            if leftMax < rightMax:
                # 左ポインタを右に移動
                l += 1
                # 新しい左側の最大高さを更新
                leftMax = max(leftMax, height[l])
                # 溜まる水の量を加算
                res += leftMax - height[l]
            else:
                # 右ポインタを左に移動
                r -= 1
                # 新しい右側の最大高さを更新
                rightMax = max(rightMax, height[r])
                # 溜まる水の量を加算
                res += rightMax - height[r]

        # 最終的に計算された水の量を返す
        return res

# 高さの配列を定義
height = [0,2,0,3,1,0,1,3,2,1]

# Solution クラスのインスタンスを作成
solution = Solution()

# trap メソッドを呼び出し、結果を表示
result = solution.trap(height)
print(result)  # 出力は 9 になる
