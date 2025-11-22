import calendar

def calculator_add(a,b):
    c = a+b
    return c
def calculator_sub(a,b):
    c = a-b
    return c
def calculator_mul(a,b):
    c = a*b
    return c
def calculator_div(a,b):
    c = a//b
    return c

x = calculator_div(11,7)

if 1 <= x <= 12 :
    print(calendar.month(2025,x)) #year,month

elif len(str(x)) == 4:
    print(calendar.calendar(x))

else:
    print("invalid")
