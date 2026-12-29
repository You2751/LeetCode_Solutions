class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        for i in range(1, len(nums)):
            if(i % 2 == 0):
                if(nums[i] > nums[i - 1]):
                    nums[i], nums[i - 1]  = nums[i - 1], nums[i]
            else:
                if(nums[i] < nums[i - 1]):
                    nums[i], nums[i - 1]  = nums[i - 1], nums[i]
        return nums