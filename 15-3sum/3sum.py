class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        result = []
        nums.sort()
        n = len(nums)
        for i in range(len(nums) - 2):
            if(i > 0 and nums[i] == nums[i - 1]):
                continue 
            if(nums[i] > 0):
                return result
            left, right = i + 1, n - 1
            while(left < right):
                check_sum = nums[left] + nums[right] + nums[i]
                if(check_sum > 0):
                    right -= 1
                elif(check_sum < 0):
                    left += 1
                else:
                    result.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while(left < right and nums[left] == nums[left - 1]):
                        left += 1
                    while(left < right and nums[right] == nums[right + 1]):
                        right -= 1
        return result