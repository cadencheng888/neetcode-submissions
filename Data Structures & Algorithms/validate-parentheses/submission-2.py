class Solution:
    def isValid(self, s: str) -> bool:

        # ([{}])
        # stack = [ )]} ]
        # char = }, curr = }
        # char = ], curr = ]
        # char = ), curr = ) => return True

        # s = [
        # char 

        stack = []

        for char in s:
            if char == '(':
                stack.append(')')
            elif char == '{':
                stack.append('}')
            elif char == '[':
                stack.append(']')
            
            else:
                if not stack:
                    return False
                curr = stack.pop()
                if char != curr:
                    return False
        if stack:
            return False
        return True