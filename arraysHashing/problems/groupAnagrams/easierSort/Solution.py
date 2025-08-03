# collectionsモジュールからdefaultdictクラスをインポート
# defaultdictは、キーが存在しない場合にデフォルト値を持つ辞書を作成するためのクラス
from collections import defaultdict

# typingモジュールからList型をインポート
# List型は型ヒントとして、関数がリストを受け取ったり返したりすることを明示するために使う
from typing import List

# Solutionクラスの定義
# 問題解決のための関数を含むクラスとして設計されており、特にインスタンス変数を持たないので
# staticに利用できるように設計されている。
class Solution:
    # groupAnagramsメソッドの定義
    # このメソッドは文字列リストを引数に取り、アナグラムごとにグループ化したリストのリストを返す
    # 関数の引数と戻り値の型をList[List[str]]として型ヒントを追加し、リストのリストであることを明示
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # defaultdictを使ってresという辞書を初期化
        # listをデフォルト値とすることで、キーが存在しない場合でも自動的に空のリストを返す
        # アナグラムのグループを格納するために使用される
        res = defaultdict(list)
        
        # 入力の文字列リスト内の各文字列sに対してループ
        # 各文字列をアナグラムとしてグループ化するため、同じ文字を持つものは同じキーに集める
        for s in strs:
            # sorted()で文字列sをソートし、アナグラムの同一性を判定するキーを生成
            # sorted()関数は文字列をソートしてリストを返すため、''.join()で再び文字列に変換
            # ソートされた結果が同じであればアナグラムと判定される
            sortedS = ''.join(sorted(s))
            
            # sortedS（ソートされた文字列）をキーにして辞書resにアクセス
            # アナグラムグループに元の文字列sを追加。キーが存在しない場合、空リストが生成され自動的に追加される
            res[sortedS].append(s)
        
        # 辞書resの全ての値をリストのリストとして返す
        # res.values()は辞書の各キーに対するリストを返し、これをlist()でリストに変換
        # アナグラムごとにグループ化されたリストを返す
        return list(res.values())

# 呼び出し例
# Solutionクラスのインスタンスを生成し、groupAnagramsメソッドを実行
solution = Solution()

# Example 1
# 入力リストstrs1を用意し、groupAnagramsメソッドでアナグラムをグループ化
# 結果をプリントして確認
strs1 = ["act", "pots", "tops", "cat", "stop", "hat"]
print("Input:", strs1)
print("Output:", solution.groupAnagrams(strs1))  # [["hat"], ["act", "cat"], ["stop", "pots", "tops"]]

# Example 2
# 1つの文字列だけを持つリストをテストケースとして使用
# アナグラムが1つしかないので、そのままリストとして返される
strs2 = ["x"]
print("Input:", strs2)
print("Output:", solution.groupAnagrams(strs2))  # [["x"]]

# Example 3
# 空文字列を持つリストをテストケースとして使用
# 空文字列はアナグラムが他にないので、単独のリストとして返される
strs3 = [""]
print("Input:", strs3)
print("Output:", solution.groupAnagrams(strs3))  # [[""]]
