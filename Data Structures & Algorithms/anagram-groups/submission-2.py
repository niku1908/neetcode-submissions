class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        mapping = {}
        ans = []
        for i in range(len(strs)):
            word = strs[i]
            word_list = list(word)
            word_list.sort()
            new_word = "".join(word_list)
            if new_word in mapping:
                mapping[new_word].append(word)
            else:
                mapping[new_word]=[word]

        for i,j in mapping.items():
            ans.append(j)
        return ans