# Program to display odd numbers from a list using list comprehension

numbers = input("Enter numbers separated by commas: ")
nums = [int(x) for x in numbers.split(",")]

odd_nums = [x for x in nums if x % 2 != 0]

print(",".join(map(str, odd_nums)))
