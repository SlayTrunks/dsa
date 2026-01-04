# find how many number of value of m is in n (n <= 10 and m can be any number)

# n = [5, 3, 2, 2, 1, 5, 5, 7, 5, 10]
# m = [10, 111, 1, 9, 5, 67, 2]

# Bruteforce approach but this ends in time complexity N*m which is higher so we donot use it

# for num in m:
#     count = 0
#     for x in n:
#         if x == num: count += 1
#     print({num: count})


# Optimal approach

# using hashing
# hashing is prestoring value into some datastructure like list/dictionary/sets and fetching it

# First approach using LISTS

# hashList = [0] * 11
# for num in n:
#     hashList[num] += 1
# print(hashList)
#
# for x in m:
#     if x < 1 or x > 10:
#         print(0)
#     else:
#         print({x: hashList[x]})

# this code has time complexity o(N+m) which is very lower than previous approach


# Second approach using DICTIONARY

# it is used when limit is not given like this question where n has value less than 10


# hashmap: dict = {}
# a = len(n)
# for i in range(0, a):
#     hashmap[n[i]] = hashmap.get(n[i], 0) + 1
# print(hashmap)
#
# for x in m:
#     if x in hashmap:
#         print({x: hashmap[x]})


# _______________________________________________________________________________________________________________________

# CHARACTER HASHING

# s = "asdjdzfaleadaed"
# q = ["a", "l", "x", "d"]
#
# hashList = [0] * 26
# # a ascii order is 97 , b is 98 and so on till z is 122
#
# for ch in s:
#     asciiValue = ord(ch)
#     index = asciiValue - 97
#     hashList[index] += 1
# print(hashList)
#
# for ch in q:
#     asciiValue = ord(ch)
#     index = asciiValue - 97
#     print({ch: hashList[index]})
