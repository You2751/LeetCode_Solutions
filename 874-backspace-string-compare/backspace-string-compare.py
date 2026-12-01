class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        string_one = string_two = ""
        for c in s:
            if(c == '#' and string_one != ""):
                string_one = string_one[:-1]
            elif(c == '#' and string_one == ""):
                continue
            else:
                string_one += c
        for c in t:
            if(c == '#' and string_two != ""):
                string_two = string_two[:-1]
            elif(c == '#' and string_two == ""):
                continue
            else:
                string_two += c
        return string_one == string_two