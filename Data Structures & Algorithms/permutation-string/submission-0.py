class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1dict = {}
        s2dict = {}
        if len(s2) < len(s1):
            return False
        for i in range(len(s1)):
            s1dict[s1[i]] = s1dict.get(s1[i], 0) + 1
        for j in range(len(s1)):
            s2dict[s2[j]] = s2dict.get(s2[j], 0) + 1
        if s1dict == s2dict:
            return True
        for i in range(len(s1), len(s2)):
            s2dict[s2[i]] = s2dict.get(s2[i], 0) + 1   # enter on the right
            leave = s2[i - len(s1)]                      # char falling off the left
            s2dict[leave] -= 1
            if s2dict[leave] == 0:                       # clean up zero entries
                del s2dict[leave]
            if s1dict == s2dict:
                return True
        return False