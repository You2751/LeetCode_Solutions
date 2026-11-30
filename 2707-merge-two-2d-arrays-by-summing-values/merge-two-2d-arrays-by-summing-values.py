class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        dic = defaultdict(int)
        for idx, val in nums1:
            dic[idx] += val
        for idx, val in nums2:
            dic[idx] += val
        result = [[key, val] for key, val in dic.items()]
        
        return sorted(result, key = lambda x:(x[0], x[1]))