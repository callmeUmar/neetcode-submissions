class Solution:
    def isValid(self, s: str) -> bool:
        stack = {"}":"{" ,"]":"[", ")":"("}
        stacker = []
        for i in s:
            if i not in stack:
                stacker.append(i)
            elif i in stack:
                if not stacker or stack[i] != stacker[-1]:
                    return False
                stacker.pop()

        return not stacker

                
