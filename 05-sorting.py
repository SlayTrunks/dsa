# -> sorting means sorting in ascending or descending order


# SELECTION SORT

nums = [5, 7, 8, 4, 1, 6, 9, 2]


# def selectionSort(nums):
#     n = len(nums)
#     for i in range(0, n):
#         min_index = i
#         for j in range(i + 1, n):
#             if nums[j] < nums[min_index]:
#                 min_index = j
#         nums[i], nums[min_index] = nums[min_index], nums[i]
#
#
# selectionSort(nums)
# print(nums)


# ___________________________________________________________________________________________________
# BUBBLE SORT


# def bubbleSort(nums):
#     n = len(nums)
#     for i in range(0, n):
#         for j in range(0, n-i-1):
#             if nums[j] > nums[j + 1]:
#                 nums[j], nums[j + 1] = nums[j + 1], nums[j]
#
#
# bubbleSort(nums)
# print(nums)


# ___________________________________________________________________________________________________
# INSERTION SORT


def insertionSort(nums):
    n = len(nums)
    for i in range(1, n):
        key = nums[i]
        for j in range(i-1, -1, -1):
            if nums[j] > key:
                nums[j + 1] = nums[j]


insertionSort(nums)
print(nums)
