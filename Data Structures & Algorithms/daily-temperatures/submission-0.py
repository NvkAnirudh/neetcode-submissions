class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)

        stack = [] # pair: index, temp

        for i, temp in enumerate(temperatures):
            while stack and stack[-1][1] < temp:
                stackInd, stackT = stack.pop()
                res[stackInd] = i - stackInd
            stack.append((i, temp))
        return res