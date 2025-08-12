# Strings: ordered,immutable, text represantation
my_string = 'hello world'
print(my_string)

char = my_string[1]
print(char)

# concatination of strings

greeting = 'hello'
name = 'Tom'
sentence = greeting + " " + name
print(sentence)

#iteration in greetings
for i in greeting:
    print(i)
# check if character is inside our substring
if 'e' in greeting:
    print('yes')
else:
    print('no')
    
mystring = '   hello world     '
mystring = mystring.strip()
print(mystring)
# converting strings to upper or lowercase
print(mystring.upper())
print(mystring.lower())
print(mystring.startswith('h'))
print(mystring.endswith('world'))
print(mystring.find('o'))
print(mystring.count('o'))
print(mystring.replace('world', 'universe'))

mystring1 = 'how are you doing today'
my_list = mystring1.split()
print(my_list)
new_string = ' '.join(my_list)
print(my_list)
print(new_string)

# formating 
#&, format(), f-strings
var = "Tom"
my_string2 = "the variable is %s" % var
print(my_string2)

var2 = "3.1234567"
m_string = "the variable is {}".format(var2)
print(m_string)

t_string = f"the variable is {var2}"
print(t_string)



