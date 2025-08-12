mylist = ['banana','orange','apple']
print(mylist)

# checking how many elements are on my list
print(len(mylist))
#appending
mylist.append('lemon')
print(mylist)

#inserting something at specific position
mylist.insert(1, 'bluebery')
print(mylist)

#removing items from the list
item = mylist.pop()
print(item)
print(mylist)

#removing specific element
items = mylist.remove('bluebery')
print(mylist)

# removing all elements from the list
items = mylist.clear()
print(mylist)

#slicing of list
