class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort()
        s.sort()
        count = ptr1 = ptr2 = 0
        while(ptr1 < len(s) and ptr2 < len(g)):
            if(s[ptr1] >= g[ptr2]):
                count += 1
                ptr2 += 1
                ptr1 += 1
            else:
                ptr1 += 1
        return count