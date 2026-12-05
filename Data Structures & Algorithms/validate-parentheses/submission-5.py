class Solution:
    def isValid(self, s: str) -> bool:

        stack = []

        for i in range(len(s)):

            print(stack)

            if s[i] == '[' or s[i] == '(' or s[i] == '{':
                stack.append(s[i])
            elif stack and s[i] in [']', ')', '}']:
                element = stack.pop()
                if s[i] == ']' and element != '[':
                    return False
                elif s[i] == ')' and element != '(':
                    return False
                elif s[i] == '}' and element != '{':
                    return False
            else:
                return False

        if stack:
            return False

        return True
            
        