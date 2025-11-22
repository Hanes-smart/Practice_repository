def plusOne( digits):
    num = digits.pop()
    nums = num + 1
    if  len(str(nums)) != len(str(num)):
        while nums>0:
            nums //= 10
            digits.append(nums)
        print(digits)
    else:
        digits.append(nums)
        print (digits)

plusOne(digits = [9])
plusOne(digits = [1,2,3])