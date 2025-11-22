a =[1,2,3,4,56,6]
print(a.pop(1))
print(a)
print(a.remove(3))
print(a)

for i in range(8,3,-1):
    print(i)

x= [1,2,2]
for i,y in enumerate(set(x)):
    print(y)
print("KK")
s ="hello"
string = map(str,s)
print(string)


class Solution:
    def romanToInt(self, s):
        add = 0
        dic = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        if pop(s) in dic(key):
            add += dic(value)
        print(add)


S = Solution()
S.romanToInt("III")
S.romanToInt("LVIII")
S.romanToInt("MCMCIV")