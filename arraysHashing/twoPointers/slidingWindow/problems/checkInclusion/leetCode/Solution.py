from collections import Counter  # collections モジュールの Counter クラスをインポート

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # cntr は s1 の文字カウントを保持する Counter オブジェクト、w は s1 の長さを保持
        cntr, w = Counter(s1), len(s1)   

        # s2 の各文字について、スライディングウィンドウを使って順にチェック
        for i in range(len(s2)):
            # 新しい文字 s2[i] が s1 のカウントリストに存在する場合、そのカウントをデクリメント
            if s2[i] in cntr: 
                cntr[s2[i]] -= 1
            # ウィンドウの左端の文字 (s2[i-w]) がカウントリストに存在する場合、そのカウントをインクリメント
            # これにより、スライディングウィンドウで範囲から外れた文字を元に戻す
            if i >= w and s2[i-w] in cntr: 
                cntr[s2[i-w]] += 1

            # Counter オブジェクトのすべての値が 0 であれば、s1 の順列が s2 内に存在することを意味する
            if all([cntr[i] == 0 for i in cntr]): 
                return True  # 順列が見つかったため True を返す

        # すべてのウィンドウを調べても順列が見つからない場合は False を返す
        return False

# インスタンスの作成
solution = Solution()

# 呼び出し例 1
s1 = "abc"
s2 = "lecabee"
# s1 の順列 "cab" が s2 に含まれるため、期待される出力は True
result = solution.checkInclusion(s1, s2)
print(result)  # 出力: True

# 呼び出し例 2
s1 = "abc"
s2 = "lecaabee"
# s1 の順列が s2 に含まれないため、期待される出力は False
result = solution.checkInclusion(s1, s2)
print(result)  # 出力: False
