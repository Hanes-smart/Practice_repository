a =[0,1,1,1,1,1,0,0,0]

def equal(a):
    res = 0
    one,zero = 0,0
    dic ={}
    l=0

    for i in range(len(a)):
        if a[i] == 0:
            zero += 1
        if a[i] == 1:
            one +=1
        equ = one - zero

        if equ == 0:
            res = i+1

        if equ not in dic:
            dic[equ] = i
        if equ in dic:
            l = i - dic[equ]
            if l > res:
                res = l
    return res

print(equal([0,1,1,1,1,1,0,0,0]))
