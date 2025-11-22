
x = int(input("Enter the program no: "))
if x == 1:
    print("To find the even or integer")
    n = int(input("Enter the no: "))
    if n%2 == 0:
        print(n,"is the even no.")
    else:
        print(n,"is the odd no.")

if x == 2:
    print("To find the whether a string is a palindrome or not")
    n = input("Enter the string: ")
    if n[::-1] == n:
        print(n + " is a palindrome")
    else:
        print(n + " is not a palindrome")

if x == 3:
    print("To move the zeroes to the list")
    n= [0,1,0,3,12]
    count = 0
    for a in n:
        if a != 0:
            n[count]= a
            count +=1 # count 0 1 2 3

    while count < len(n):
        n[count] = 0
        count +=1
    print(n)

if x ==4 :
    print("The check it is a word or a vowel.")
    n = input("Enter the character:")
    a = ["A","E","I","O","U","a","e","i","o","u"]
    for i in a:
        if i in a:
            print(n," is a vowel")
            break
        else:
            print(n," is a consonant")












