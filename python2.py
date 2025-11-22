def sum(x,y):
    x = int(x,2) #binary
    y = int(y,2)

    total = x+y

    result  = bin(total)[2:]    #converts to binary string
    result = result.lstrip('0')
    return result if result else '0'

print(sum("1101",'111'))


#User function Template for python3

class Solution:
    def extractMaximum(self,S):
        l= []
        a = ''
        for i in S:
            if i.isalnum():
                a += i
            else:
                l.append(a)
                a = ''
        if len(l) == 0:
            return -1
        else:
            return str(max(a,key =int(a)))

s = Solution()
print(s.extractMaximum('100klh564abc365bg'))