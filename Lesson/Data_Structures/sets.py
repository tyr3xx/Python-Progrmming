#Create set
# my_set = {1,2,3,4}
# another = set([3,4,5])

# print(my_set)
# print(another)

a = {1.2,3}
b = {3,4,5}

#Union
print(a|b)

#Intersection
print(a & b)
print(a.intersection(b))

#Difference
print(a - b)
print(a.difference(b))#can be inversed

#SymmetricDifference
print(a ^ b)
print(a.symmetric_difference(b))

#set Membership
print(2 in a)
print(5 in a)
