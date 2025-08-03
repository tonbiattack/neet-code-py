class MinStack:
    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
#         条件式 self.minStack[-1] if self.minStack else val
# この部分は「条件付き式（条件演算子）」と呼ばれるもので、Python では「A if 条件 else B」の形式で書きます。
# この式の動作は以下の通りです：
# self.minStack が非空（True と評価される）場合は、self.minStack[-1]（self.minStack の最後の要素）が返されます。
# self.minStack が空の場合（False と評価される場合）、val が返されます。
        val = min(val, self.minStack[-1] if self.minStack else val)
        self.minStack.append(val)

    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minStack[-1]
