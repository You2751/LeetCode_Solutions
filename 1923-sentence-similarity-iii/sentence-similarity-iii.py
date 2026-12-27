class Solution:
    def areSentencesSimilar(self, a: str, b: str) -> bool:
        a = a.split()
        b = b.split()
        if(len(a) < len(b)):
            a, b = b, a
        start = 0
        while(start < len(b) and a[start] == b[start]):
            start += 1
        if(start == len(b)):
            return True
        end = len(b) - 1
        end2 = len(a) - 1
        while(end >= 0 and end2 >= 0 and b[end] == a[end2]):
            end -= 1
            end2 -= 1
        distance = start + len(a) - end2 - 1
        print(distance)
        return distance >= len(b)