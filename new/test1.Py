names = ["hmoaa", "faisle", "ream", "glale"]
languges = ["Arabic", "English", "C++", "Python"]
names.insert(0, "here") # to adding new Elemaent in list index 0.
names.append("heelo")   # to adding new Element in list last index.
print (names)

languges.remove("English")
print (languges)
languges.clear() # to remove all elements .
print (languges)

remo = names.pop() # to remove last element and store it in the varible.
print (names)
print (remo)

print (names.index("ream")) # ask if this elemant in the list and where is it.
print (names.count("ream")) # to now how many elements with same name .

names.sort() # to ongnize all list elements.

print (names)

newlist1 = ["rear", "sear" , "tear"]

newlist2 = newlist1

newlist1.append("saro")

print (newlist1)
print (newlist2)

newlist2 = newlist1.copy () # make a copy of newlist1 but this copy dont change if we change any thing in newlist1.

newlist1.append("naro")

print (newlist1)
print (newlist2)

#---------------------------------------------------------
# tupels :
# 1- like lists 
# 2- its elelments inside () not [] like lists
# 3- u cant change its values during run program .
print ("======================================")
map = (15,60)
print (map[0])
print (map)
list_of_tupels = [(5,3), (20,30), (3,4)] # make list of tuples but u cant change it during run program.
print (list_of_tupels)
print (list_of_tupels[0][0])
