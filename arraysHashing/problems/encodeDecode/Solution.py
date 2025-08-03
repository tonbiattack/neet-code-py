from typing import List

class Solution:
    def encode(self, strs: List[str]) -> str:
        # 結果のエンコード文字列を初期化
        res = ""
        
        # 各文字列についてループし、長さ + '#' + 文字列の形式で結合
        for s in strs:
            # 各文字列の長さと「#」で区切り、その後に文字列を追加
            res += str(len(s)) + "#" + s
        return res

    def decode(self, s: str) -> List[str]:
        # 結果のリストを初期化
        res = []
        i = 0
        
        # エンコード文字列全体をループしてデコード
        while i < len(s):
            j = i
            # 「#」の位置を見つけるまで進むことで、文字列の長さを取得する部分を見つける
            while s[j] != '#':
                j += 1
            # 文字列の長さを「#」の前の数値として取得
            length = int(s[i:j])
            # iを次の文字列の開始位置に更新（「#」の次の位置）
            i = j + 1
            # 取得した長さ分の文字を抽出しリストに追加
            j = i + length
            res.append(s[i:j])
            # iを次の文字列の開始位置に更新
            i = j
            
        return res

# 呼び出し箇所の例
solution = Solution()

# エンコードする文字列のリスト
input_strs = ["neet", "code", "love", "you"]

# エンコード
encoded = solution.encode(input_strs)
print("Encoded:", encoded)  # 例: "4#neet4#code4#love3#you"

# デコード
decoded = solution.decode(encoded)
print("Decoded:", decoded)  # 例: ["neet", "code", "love", "you"]

# 確認用
assert decoded == input_strs  # 元のリストと一致するか確認
