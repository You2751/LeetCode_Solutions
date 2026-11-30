class Solution:
    def validPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        idx = None
        while(left <= right):
            if(s[left] == s[right]):
                left += 1
                right -= 1
            else:
                left_string = s[:left] + s[left + 1:]
                right_string = s[:right] + s[right + 1:]
                return left_string == left_string[::-1] or right_string == right_string[::-1]
        return True