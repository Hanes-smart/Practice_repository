import random
import time

OPERATORS =["+","-","*"]
MIN_OPERAND =3
MAX_OPERAND = 12
TOTAL_PROBLEMS =5
def generate_problem():
    left =random.randint(MIN_OPERAND,MAX_OPERAND)  #returns interger
    right =random.randint(MIN_OPERAND,MAX_OPERAND)
    operator =random.choice(OPERATORS)       # selects random number
    expr = str(left)+ " " +operator+ " " +str(right)
    answer = eval(expr) #returns the value of th str i.e "1 +1" returns 2(integer form)
    return expr,answer
wrong =0
input("Press enter to start")
print("--------------------")
start_time = time.time()# denotes th present time

for i in range(TOTAL_PROBLEMS):
    expr,answer =generate_problem()
    while True:
        guess =input("Problem #" + str(i+1) + ": " + expr + " = ")
        if guess == str(answer):
            break
        wrong +=1

end_time = time.time()
# print(start_time,"\n ",end_time)
total_time = end_time -start_time
print("--------------------")
print("Nice work!yoy finished in",total_time,"sec!")
