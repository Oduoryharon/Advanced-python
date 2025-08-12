# Collection: counter, namedtuple, orderdict, defaultdict, deque
from collections import Counter
from collections import namedtuple
from collections import OrderedDict
from collections import defaultdict
from collections import deque

a = "aaaaabbbbbccc"
my_counter = Counter(a)
print(my_counter)
print(my_counter.items())
print(my_counter.keys())
print(my_counter.values())
print(my_counter.most_common(1))
print(list(my_counter.elements()))


point = namedtuple('point', 'x,y')
pt=point(1, -4)
print(pt.x, pt.y)

ordered_dict = OrderedDict()
ordered_dict['a'] = 1
ordered_dict['b'] = 2
ordered_dict['c'] = 3
ordered_dict['d'] = 4
print(ordered_dict)

d = defaultdict(int)
d['e'] = 5
d['f'] = 6
d['g'] = 7
d['h'] = 8
print(d['h'])

d = deque()

d.append(1)
d.append(2)
d.appendleft(3)
d.pop()
d.extend([4,5,6])
d.rotate(2)
print(d)




