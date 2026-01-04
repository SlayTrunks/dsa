# Factors of a number
# from math import sqrt
# n = 36
#
# num = n
# factors: list = []
#
# factors.append(1)
# for i in range(2, int(sqrt(num))+1):
#     if num % (i) == 0:
#         factors.append(i)
#         factors.append(num//i)
# factors.remove(sqrt(num))
# factors.append(n)
# print(factors)


# Armstrong number
# n =1243
# num = n
#
# length = len(str(n))
# total = 0
# while num > 0:
#     last_digit = num % 10
#     total = total + last_digit**length
#     num = num//10
#
#
# if (total == n):
#     print("armstrong number")
# else:
#     print("not armstrong number")


# Palindrome number
# n = 2321
# num = n
# result = 0
#
# while num > 0:
#
#     last_digit = num % 10
#     result = (result * 10) + last_digit
#     num = num // 10
#
# if result == n:
#     print("it is palndrom")
# else:
#     print("not palindrome")


# COUNT THe NUMBER

# num = n
# count = 0
# while num > 0:
#     count+=1
#     num = num//10
# print(count)

# OR

# from math import *
#
# num = int(log10(n)+1)
# print(num)


# PRINT THE REVERSE
# num = n
#
# while num > 0:
#     last_digit = num % 10
#     print(last_digit)
#     num = num // 10
