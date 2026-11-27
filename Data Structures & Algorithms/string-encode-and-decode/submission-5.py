class Solution:

    def encode(self, strs: List[str]) -> str:
        restr = ""
        for s in strs:
            restr += str(len(s)) + "#" + s
        return restr



    def decode(self, s: str) -> List[str]:
        # res = []
        # i = 0
        # while i < len(s):
        #     hash_pos = s.find('#',i) #finding # from starting position i
        #     lengt = int(s[i:hash_pos])
        #     start = hash_pos+1
        #     end = start + lengt
        #     word = s[start:end]
        #     res.append(word)
        #     i = end
        # return res
        res,i = [],0
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            length = int(s[i:j])
            res.append(s[j+1:j+1+length])
            i = j+1+length
        return res
