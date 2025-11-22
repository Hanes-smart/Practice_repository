import calendar

a=int(input("enter operation: "))
if a==1:
    a1=int(input("enter n1: "))
    a2=int(input("enter n2: "))
    ad=a1+a2
    if ad<=12:
        print(calendar.month(2025,ad))
    elif 1000<ad<10000:
        print(calendar.calendar(ad))
elif a==2:
    a1=int(input("enter n1: "))
    a2=int(input("enter n2: "))
    sub=a1-a2
    if sub<=12:
        print(calendar.month(2025,sub))
    elif 1000<sub<10000:
        print(calendar.calendar(sub))
elif a==3:
    a1=int(input("enter n1: "))
    a2=int(input("enter n2: "))
    mu=a1*a2
    if mu<=12:
        print(calendar.month(2025,mu))
    elif 1000<mu<10000:
        print(calendar.calendar(mu))
elif a==4:
    a1=int(input("enter n1: "))
    a2=int(input("enter n2: "))
    di=a1/a2
    if di<=12:
        print(calendar.month(2025,di))
    elif 1000<di<10000:
        print(calendar.calendar(di))