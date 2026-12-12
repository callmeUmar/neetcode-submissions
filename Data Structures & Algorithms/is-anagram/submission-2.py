class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
                return False

        alph = [0] * 26 
        
        for a , b in zip(s, t):
            alph[ord(a) - ord("a")] += 1
            alph[ord(b) - ord("a")] -= 1

        return all(x == 0 for x in alph)
            
        


    
        


        
            

