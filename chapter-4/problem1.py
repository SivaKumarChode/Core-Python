
l=[1,2,3,"siva",True,4,5,6]
l2=["s","i","v","a"]

l3=[1,3,6,4,7,9,2,3,5]

# add an element end of the list--
l.append("hello")

# combine two lists ---
extend=l.extend(l2)

# insert the values in a particular index--
l.insert(1,"s")

# remove a value
l.remove("s")
l.remove("s")

# removes the last element from the list
print(l.pop())

# return particular index number
print(l.index("siva"))

# count the particular values repeated  present in the list
print(l.count("siva"))

# sorting into assigning order
l3.sort() 

# reversing the list
l3.reverse()

print(l3)
print(l)





