class Solution:
    def sortJumbled(self, mapping: list[int], nums: list[int]) -> list[int]:
        dic = defaultdict(int)
        for idx, num in enumerate(mapping):
            dic[idx] = num
        maps = defaultdict(int)
        def get_map(num):
            arr = []
            if not num:
                return dic[num]
            while(num):
                digit = num % 10
                arr.append(str(dic[digit]))
                num //= 10
            arr = arr[::-1]
            arr = "".join(arr)
            return int(arr)
        nums.sort(key = lambda x:(get_map(x)))    
        return nums