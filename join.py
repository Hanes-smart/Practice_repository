class Solution:
    def generateParenthesis(self,n):
        result = []
        def generate(O,C,curr):
            if O==C==0:  #base case
                result.append(curr)
                return
            if O>0:
                generate(O-1,C,curr+'(')
            if O<C:
                generate(O,C-1,curr+')')
        generate(n,n,'')
        return result

S = Solution()
print(S.generateParenthesis(3))


class Solution:
    def longestValidParentheses(self, s):
        count1, count2 = 0,0
        if len(s)==0:
            return 0
        for i in range(len(s)):
            if s[i] == "(":
                count1 += 1
            else:
                count2 += 1
        return 2*min(count1, count2)
S  = Solution()
print(S.longestValidParentheses(""))
print(S.longestValidParentheses(")()())"))


class Solution:
    def longestValidParentheses(self, s):
        count1= 0
        if len(s)==0:
            return 0
        for i in range(len(s)):
            if s[i] == "(":
                count1 += 1
            if S[i]
        return count1
S  = Solution()
print(S.longestValidParentheses(")("))
print(S.longestValidParentheses(")()())"))