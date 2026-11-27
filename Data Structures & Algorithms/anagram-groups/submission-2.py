class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        index_map = {}
        for i,word in enumerate(strs):
            sorted_word = "".join(sorted(word))
            if sorted_word not in index_map:
                index_map[sorted_word]= []
            index_map[sorted_word].append(i)
        result = []
        for ind in index_map.values():
            group = []
            for idx in ind:
                group.append(strs[idx])
            result.append(group)
        return result
            

        