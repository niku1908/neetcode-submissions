class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        
        mapping = {}
        for i in range(len(order)):
            mapping[order[i]]=i

        for i in range(len(words)-1):
            word1 = words[i]
            word2 = words[i+1]
            flag = False
            for j in range(min(len(word1), len(word2))):

                if mapping[word1[j]]>mapping[word2[j]]:
                    return False
                elif mapping[word1[j]]<mapping[word2[j]]:
                    flag = True
                    break


            if flag==False and len(word1)>len(word2):
                return False

        return True