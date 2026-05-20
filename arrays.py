import array as ar

# create an array
array_num = ar.array("i" , [1, 2, 3, 4, 5 , 3 , 3])
print(array_num)

# counting the frequency
c = array_num.count(3)
print(c)

#reverse the array
array_num.reverse()
print(array_num)

#printing without the "i"
for i in range(7):
    print(array_num[i],  end = " ")

# inserting new numbers
array_num.insert(1 , 43)
print(array_num)

# append
array_num.append(4)
print(array_num)

# needing a value
print(array_num[4])