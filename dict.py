user:dict = {0:"Mario",1:"Luigi",2:"james"}
print(user.values())
print(user.keys())
print(user.pop(2))
print(user.popitem())

s ="hanes harini"
i= s.find("i")
print(i)
strs = ["flower","flow","flight"]

xor =2^2^2
print(xor)


class Solution:
    def longestCommonPrefix(self, strs):
        nums = min(len(s) for s in strs)
        num = strs[0][:nums]
        for i in range(1,len(strs)):
            count = ""
            for j in range(len(num)):
                if strs[i][j] == num[j]:
                    count+=  num[j]
                else:
                    break
            num =count
        return num

S= Solution()

print(S.longestCommonPrefix(["cir","car"]))