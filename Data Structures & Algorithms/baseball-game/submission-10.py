class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []

        for op in operations:
            if op == '+':
                first = stack[-2]
                second = stack[-1]
                stack.append(first + second)
            elif op == 'C':
                stack.pop()
            elif op == 'D':
                first = stack[-1]
                stack.append(2 * first)
            else:
                stack.append(int(op))
        
        return sum(stack)
        