class Solution:
    def romanToInt(self, s: str) -> int:
                
        roman = {
            "I": 1, "V": 5, "X": 10,
            "L": 50, "C": 100, "D": 500, "M": 1000
        }
        curr=0
        j=1
        if len(s)==1:
            return roman[s]
        for i in range(len(s)):
            if roman[s[i]]<roman[s[j]]:
                curr-=roman[s[i]]
            else:
                curr+=roman[s[i]]
            j+=1
            if j>=len(s):
                curr+=roman[s[j-1]]
                break
        return curr