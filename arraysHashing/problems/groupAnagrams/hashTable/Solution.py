# typingモジュールからListをインポート
# Listはリストの型指定に使用し、コードの型チェックを助ける
from typing import List

# collectionsモジュールからdefaultdictをインポート
# defaultdictは辞書を扱う際、キーが存在しない場合でもデフォルトの値を提供してくれる
from collections import defaultdict

# Solutionクラスの定義
class Solution:
    # groupAnagramsメソッドを定義し、入力として文字列リストstrsを受け取る
    # 出力は、アナグラムごとにグループ化されたリストのリスト
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # アナグラムごとのグループを格納するための辞書を初期化
        # defaultdict(list)を使用することで、キーが存在しない場合は自動的に空リストを作成
        res = defaultdict(list)
        
        # 入力の各文字列sに対して処理を行うループ
        for s in strs:
            # 長さ26のリストを作成し、アルファベットの各文字の出現回数を記録するために使用
            # 英語アルファベットは26文字のため、各インデックスは'a'〜'z'をカウント
            count = [0] * 26  # 例：count[0] は 'a' の数、count[1] は 'b' の数を表す
            
            # 現在の文字列s内の各文字cに対して処理を行うループ
            for c in s:
                # 文字cのASCIIコードを取得し、'a'のASCIIコードを引くことで0〜25の範囲のインデックスを取得
                # 取得したインデックスに対応する位置の値を1増加し、文字cの出現回数を記録
                count[ord(c) - ord('a')] += 1  # ord(c)は文字cのASCIIコードを取得
            
            # countリストをタプルに変換して辞書のキーに使用
            # タプルは変更不可（イミュータブル）なので、辞書のキーとして適している
            res[tuple(count)].append(s)
        
        # 辞書resの各値（アナグラムのリスト）を取り出し、リストとして返す
        return list(res.values())

# Solutionクラスのインスタンスを作成
sol = Solution()

# テストデータの文字列リストを用意
# このリスト内の文字列は、アナグラムのグループに分類される
strs = ["act", "pots", "tops", "cat", "stop", "hat"]

# groupAnagramsメソッドを呼び出してアナグラムをグループ化した結果を取得
result = sol.groupAnagrams(strs)

# 結果を出力して、アナグラムが正しくグループ化されていることを確認
print(result)
