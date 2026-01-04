nums = [5, 6, 7, 7, 2, 1, 2, 3, 5, 3, 1, 5, 6, 7, 7, 5, 4, 3, 3, 5]


# USING NORMAL APPROACH

# freqMap: dict = {}
#
# for i in range(0, len(nums)):
#     if nums[i] in freqMap:
#         freqMap[nums[i]] += 1
#     else:
#         freqMap[nums[i]] = 1


# USING HASHMAP

hashmap: dict = {}
n = len(nums)

for i in range(0, n):
    hashmap[nums[i]] = hashmap.get(nums[i], 0) + 1
# if nums[i] doesnt exist in hashmap it returns 0 and it will be added to 1
# to become 1
# if nums[i] exists in hashmap it returns its value and it will be added to 1
# to become value+1
print(hashmap)
