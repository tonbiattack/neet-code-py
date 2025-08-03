class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # 重複のない文字を格納するためのセットを作成
        charSet = set()
        
        # 左ポインタを初期化
        l = 0
        
        # 結果（最長の長さ）を格納する変数
        res = 0

        # 右ポインタを文字列の最初から最後までループ
        for r in range(len(s)):
            # s[r]が既にcharSetにある場合、重複があるのでwhileループで調整
            while s[r] in charSet:
                # 左ポインタの文字をセットから削除し、ウィンドウを縮める
                charSet.remove(s[l])
                l += 1  # 左ポインタを右に移動して重複を解消する
        
            # 新しい文字をセットに追加
            charSet.add(s[r])
            
            # 現在のウィンドウサイズを計算し、最大値を更新
            res = max(res, r - l + 1)

        return res

if __name__ == "__main__":
    solution = Solution()
    # サンプル文字列
    s1 = "zxyzxyz"
    s2 = "xxxx"
    
    # 結果出力
    print(solution.lengthOfLongestSubstring(s1))  # 出力: 3
    print(solution.lengthOfLongestSubstring(s2))  # 出力: 1
