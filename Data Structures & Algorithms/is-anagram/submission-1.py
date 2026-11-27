class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d = {} 
        for i in s:
            d[i] = d.get(i,0)+1
        e = {}
        for i in t:
            e[i] = e.get(i,0)+1
        if d == e:
            return True
        return False
