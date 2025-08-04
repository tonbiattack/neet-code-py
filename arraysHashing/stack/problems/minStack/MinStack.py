#問題:
# 最小値を効率的に取得できるスタックを実装する問題です。
# スタックは、LIFO（Last In First Out）構造で、最後に追加された要素が最初に取り出されます。
# このスタックは、push、pop、top、およびgetMinの操作をサポートします。
# getMinは、現在のスタック内の最小値をO(1)の時間で取得できる必要があります。
# 解法:
# スタックと最小値を保持する別のスタックを使用します。
# push操作では、値をスタックに追加し、最小値スタックにも現在の値と既存の最小値を比較して追加します。
# pop操作では、両方のスタックから要素を削除します。
# top操作は、通常のスタックのトップ要素を返し、getMinは最小値スタックのトップ要素を返します。

class MinStack:
    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        val = min(val, self.minStack[-1] if self.minStack else val)
        self.minStack.append(val)

    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minStack[-1]

#テスト
if __name__ == "__main__":
    minStack = MinStack()
    minStack.push(-2)
    minStack.push(0)
    minStack.push(-3)
    print(minStack.getMin())  # -3
    minStack.pop()
    print(minStack.top())     # 0
    print(minStack.getMin())  # -2
