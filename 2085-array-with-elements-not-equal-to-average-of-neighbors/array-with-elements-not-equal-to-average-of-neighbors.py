class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        for i in range(1, len(nums)):
            if(i % 2 == 1):
                # prev --> Down
                # currnet --> Up 
                # Swap
                # Now --> Down, Up
                if(nums[i] > nums[i - 1]):
                    nums[i], nums[i - 1] = nums[i - 1], nums[i]
            else:
                # Prev --> Up 
                # Current --> Down
                # Swap
                # now Up, Down
                if(nums[i] < nums[i - 1]):
                    nums[i], nums[i - 1] = nums[i - 1], nums[i]
        return nums