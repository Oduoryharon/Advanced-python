# Sets: unordered, mutable, no duplication
myset = {1,2,3,4,4,3,2}
print(myset)

myset2 = set('hello world')
print(myset2)
# creating an empty set
myset3 = set()
myset3.add(1)
myset3.add(2)
myset3.add(3)

# removing elements from my set
myset.discard(3)

print(myset3)

# looping througn my set

for x in myset:
    print(x)

# checking if elements exists in our set

if 1 in myset:
    print('yes')

# union and intersections

odds = {1, 3, 5, 7, 9}
evens = {0, 2, 4, 6,8}
primes = {2, 3, 5, 7}

u = odds.union(evens)
print(u)

i = odds.intersection(evens)
print(i)

k = odds.intersection(primes)
print(k)

v = evens.intersection(primes)
print(v)

# Calculating the differences of sets
setA = {1, 2, 3, 4, 5, 6, 7, 8, 9}
setB = {1, 2, 3, 10, 11, 12}

diff = setA.difference(setB)
print(diff)

differ = setA.symmetric_difference(setB)
print(differ)

#frozen set

a = frozenset([1,2,3,4])
print(a)


