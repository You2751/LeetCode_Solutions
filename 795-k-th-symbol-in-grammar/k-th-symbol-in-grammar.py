class Solution:
    def kthGrammar(self, n: int, k: int) -> int:
        left, right = 1, 2**(n - 1)
        curr = 0
        while(left < right):
            mid = (left + right) // 2
            if(k <=  mid):
                right = mid
            else:
                left = mid + 1
                curr = 1 - curr
        return curr