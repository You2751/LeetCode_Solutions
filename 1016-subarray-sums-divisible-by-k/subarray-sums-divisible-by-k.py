class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        result = curr_sum = 0
        prefix = defaultdict(int)
        prefix[0] = 1
        for num in nums:
            curr_sum += num
            remainder = curr_sum % k 
            result += prefix[remainder]
            prefix[remainder] += 1
        return result