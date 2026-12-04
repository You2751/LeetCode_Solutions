class Solution:
    def findMatrix(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        result = []
        for num in nums:
            row = 0
            while(row < len(result)):
                if(num not in result[row]):
                    break
                row += 1
            if(row == len(result)):
                result.append([])
            result[row].append(num)
        return result