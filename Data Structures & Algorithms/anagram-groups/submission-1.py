class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        groups = {}

        for word in strs:
            alph = 26 * [0]
            for ch in word:
                alph[ord(ch) - ord("a")] += 1
                
            key = tuple(alph)

            if key in groups:
                groups[key].append(word)
            else:
                groups[key] = [word]

        return list(groups.values())
        

                
            
            
