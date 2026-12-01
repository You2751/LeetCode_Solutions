class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        dic = defaultdict(int)
        for i in range(k):
            dic[blocks[i]] += 1
        if("W" in dic):
            result = dic["W"]
        else:
            return 0
        for i in range(k, len(blocks)):
            dic[blocks[i]] += 1
            dic[blocks[i - k]] -= 1
            result = min(result, dic["W"])
        return result