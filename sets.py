# set of integers
my_set = {1, 2, 3,}
print(my_set)

my_set = {2 , 3, 3, 3, 1 ,}
print(my_set)

# set of mixed data types
my_set = {1.0 , "Hello", (1, 2, 3)}
print(my_set)
 
list = [12 , 11 , 9 , 8]
print(set(list))

my_set.pop()
print(my_set)

# union
set1 = {1, 2, 3, 4}
set2 = {2 , 3, 4 , 5 , 6}
print(set1.union(set2))

# intersection
set1 = {1, 2, 3, 4}
set2 = {2 , 3, 4 , 5 , 6}
print(set1.intersection(set2))

#difference
print(set1.difference(set2))
print(set2.difference(set1))

# symmetric difference
print(set1.symmetric_difference(set2))
print(set2.symmetric_difference(set1))