# Dictionary: key-value pairs, unordered, Mutable
mydict = {'name': 'max', 'age':28, 'city':
          'New York' }
print(mydict)    
#accessing the values

value = mydict['name']
print(value)

# Adding new value pair
mydict['email'] = 'max@abc.com'
print(mydict)

# deleting items also you can use the pop method
del mydict['name']
print(mydict)

# checking if key is inside our dictionary
if 'email' in mydict:
    print(mydict['email'])

# OR
try:
    print(mydict['email'])
except:
    print('Error')
    
# looping through a dictionary
for key in mydict:
    print(key)

#copying my dictionary

mydict_copy = mydict
print(mydict_copy)












