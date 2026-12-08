class Solution:
    def numOfSubarrays(self, arr: list[int]) -> int:
        mod = 10**9 + 7
        prefix = result = 0
        even, odd = 1, 0
        for num in arr:
            prefix += num
            if(prefix % 2 == 1):
                result += even
                odd += 1
            else:
                result += odd
                even += 1
        return result % mod