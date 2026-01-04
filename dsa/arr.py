import array

arr = array.array

val = arr("i", [1, 2, 3, 4, 5])  # i means integer

# for x in val:
#     print(x, end=" ")

# print(val.typecode)  # datatype is called typecode here

# val.reverse()
# for i in val:
#     print(i, end=",")

# val.insert(0, 10)  # (index,number)
# # insert adds new value in the given index and shifts other to upcoming index
# print(val)

# val.append(100)
# print(val)

# val[0] = 0 # to replace items in index
# print(val)

# copyArray = arr(val.typecode, (x**2 for x in val))
# print(copyArray)

# val.pop(2)  # delete the index - if index not given last value willbe deleted
# print(val)

# val.remove(4)  # delete the value

# val1 = val[0:2] # copy the index from 0 to 2 from array val
# print(val1)

# val1 = val[2:0:-1]  # copy the index from 0 to 4 and reverse
# print(val1)

# val1 = val[::-1]  # copy the whole val array in reverse
# print(val1)

# i = val.index(4)  # searches the index of 4 in the array
# print(i)
