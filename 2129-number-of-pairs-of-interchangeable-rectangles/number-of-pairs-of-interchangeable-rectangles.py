class Solution:
    def interchangeableRectangles(self, rectangles: list[list[int]]) -> int:
        result = 0
        dic = defaultdict(int)
        for w, h in rectangles:
            result += dic[w / h]
            dic[w / h] += 1
            
        return result
