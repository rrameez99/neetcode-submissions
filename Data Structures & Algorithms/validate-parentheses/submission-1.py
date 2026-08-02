class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        match = {')': '(', '}': '{', ']': '['}   # closer -> its opener
        for c in s:
            if c in match:                # c is a closing bracket
                if not stack or stack[-1] != match[c]:
                    return False          # nothing to match, or wrong opener
                stack.pop()               # correct match — remove the opener
            else:                         # c is an opening bracket
                stack.append(c)
        return len(stack) == 0     