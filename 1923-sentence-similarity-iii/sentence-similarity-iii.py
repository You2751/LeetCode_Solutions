class Solution:
    def areSentencesSimilar(self, a: str, b: str) -> bool:
        a  = a.split()
        b = b.split()
        if(len(a) > len(b)):
            a, b = b, a
        n = len(a)
        i = 0
        while(i < n and a[i] == b[i]):
            i += 1
        idx2 = len(b) - 1
        j = n - 1
        while(j >= 0 and a[j] == b[idx2]):
            j -= 1
            idx2 -= 1
        return j < i