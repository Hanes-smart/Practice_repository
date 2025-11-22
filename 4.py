
def rev(x):
    s =  x.split(" ")
    l = [i[::-1] for i in s]
    return " ".join(l[::-1])

print(rev("hsadsf jufsfyr uhsfjs"))


def move(x):
    l= []
    for i in x:
        if i !=0:
            l.append(i)
    a = len(x) - len(l)
    x = l

    for _ in range(a):
        x.append(0)
    return x
print(move([0,1,3,0,12]))


from collections import deque
x= [1,2,3,4,5]
S =9
add = 0
l=[]
d = deque(x)
temp = 1
while temp != 0:
    for i in range(len(d)):
        if add <S:
            add += d[i]
            l.append(d[i])
        elif add == S:
            print(l)
            temp = 0
        else:
            d.popleft()
            l,add =[],0




