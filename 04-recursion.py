# Basic example


# count = 0
#
#
# def func():
#     global count
#     if count == 4:
#         print("done")
#         return
#     else:
#         print("insane")
#         count = count + 1
#         func()
#
#
# func()


# Table of input

# num = 1
#
# x = int(input("enter your number"))
#
#
# def table():
#     global num
#     if num == 11:
#         return
#
#     print(f"{x} * {num} = {x*num}")
#     num = num + 1
#     table()
#
#
# table()


# ____________________________________________________________________________

# RECURSION WITH PARAMETER

# print number X for n number of times using recursion

# def func(x, n):
#     if n == 0:
#         return
#     print(x)
#     func(x, n-1)
#
#
# func(15, 4)


# print 1 to n using recursion

#
# def func(i, n):
#     if i > n:
#         return
#     print(i)
#     func(
#         i + 1, n
#     )  # when using head recursion ie print downward then it will reverse number means n to 1 is printed
#
#
# func(1, 10)


# ____________________________________________________________________________

# PARAMETERIZED Recursion

# sum of 1 to n

#
# def func(sum, i, n):
#     if i > n:
#         print(sum)
#         return
#     func(sum + i, i + 1, n)
#
#
# func(0, 1, 10)


# ____________________________________________________________________________

# FUNCTIONAL Recursion

# sum of 1 to n


# crate a flow
# create the base condition


# def func(n):
#     if(n ==1):
#         return 1
#     return n + func(n - 1)
#
#
# print(func(10))


# factorial of a number


# def func(n):
#     if n == 0 or n == 1:
#         return 1
#     return n * func(n - 1)
#
#
# print(func(5))


# __________________________________________________________________

# REVERSE AN ARRAY WITH RECURSION

# num = [5, 7, 3, 2, 6, 1, 5, 9]
# left = 0
# right = len(num) - 1
#
#
# def func(num, left, right):
#     if left >= right:
#         return
#     else:
#         num[left], num[right] = num[right], num[left]
#         func(num, left + 1, right - 1)
#
#
# func(num, left, right)
# print(num)


# FIBONACCHI NUMBER


# def func(num):
#     if num == 0 or num == 1:
#         return num
#     return func(num - 1) + func(num - 2)
#
#
# ans = func(7)
# print(ans)


