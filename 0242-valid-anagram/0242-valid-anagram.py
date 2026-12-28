class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # # OTHER SOLUTION 02
        # return sorted(s) == sorted(t)

        # # OTHER SOLUTION 01
        # return Counter(s) == Counter(t)


        # EFFICIENT SOLUTION
       
        if len(s) != len(t):
            return False
        countS, countT = {}, {}
        for i in range(len(s)):
            countS[s[i]] = countS.get(s[i], 0) + 1
            countT[t[i]] = countT.get(t[i], 0) + 1
        
        for ch in s:
            if countS[ch] != countT.get(ch, 0):
                return False

        return True


    