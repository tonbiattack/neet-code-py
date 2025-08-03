from typing import List  # typingモジュールからList型をインポートします。これにより、関数の引数や戻り値の型を指定できます。

class Solution:  # Solutionクラスを定義します。
    def productExceptSelf(self, nums: List[int]) -> List[int]:  # メソッドproductExceptSelfを定義します。このメソッドは、整数のリストnumsを引数にとり、整数のリストを返します。
        # 結果を格納する配列を初期化します。初期値は全て1です。
        # [1] * len(nums)は、要素数がnumsと同じで全ての要素が1の配列を作成します。
        res = [1] * (len(nums))

        # prefix変数を1で初期化し、左から右へ積を計算していきます。
        # prefixは現在の位置よりも前の全ての要素の積を表します。
        prefix = 1
        for i in range(len(nums)):  # インデックスiを0からnumsの長さ-1まで順に取得します。
            # 現在の位置にprefixの値を設定します。
            # res[i]にprefixを格納することで、i番目の要素を除く左側の積を格納します。
            res[i] = prefix
            # prefixを更新し、次の要素に対して積を計算できるようにします。
            # nums[i]を掛けることで、次の位置に進む際に必要な積が計算されます。
            prefix *= nums[i]

        # postfix変数も1で初期化し、今度は右から左へ積を計算していきます。
        # postfixは現在の位置よりも後ろの全ての要素の積を表します。
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):  # インデックスiをnumsの最後から0まで逆順に取得します。
            # 現在の位置の要素をpostfixで掛け合わせます。
            # res[i]には、i番目の要素を除く右側の積が掛け合わされます。
            res[i] *= postfix
            # postfixを更新し、次の要素に対して積を計算できるようにします。
            # nums[i]を掛けることで、次の位置に進む際に必要な積が計算されます。
            postfix *= nums[i]

        # 結果を返します。resには、各位置iにおいてnums[i]以外の積が格納されています。
        return res

# 使用例
if __name__ == "__main__":  # メイン実行部を定義します。スクリプトが直接実行された場合にのみ以下のコードが実行されます。
    solution = Solution()  # Solutionクラスのインスタンスを作成します。
    
    # Example 1
    nums1 = [1, 2, 4, 6]  # 入力の配列nums1を定義します。
    print("Input:", nums1)  # 入力を表示します。
    print("Output:", solution.productExceptSelf(nums1))  # メソッドproductExceptSelfを呼び出し、出力を表示します。期待される出力は[48, 24, 12, 8]です。
    
    # Example 2
    nums2 = [-1, 0, 1, 2, 3]  # 別の入力の配列nums2を定義します。
    print("Input:", nums2)  # 入力を表示します。
    print("Output:", solution.productExceptSelf(nums2))  # メソッドproductExceptSelfを呼び出し、出力を表示します。期待される出力は[0, -6, 0, 0, 0]です。
