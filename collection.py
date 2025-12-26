# Collections : Counter , namedTuple, Ordereddict, 
# Default dicttionary , deque

from collections import Counter
a="aaabbbaaa"
my_counter=Counter(a)
print(type(my_counter))
print(my_counter.keys())  # gives list with tuples 

print(my_counter.most_common(1))
print(my_counter.most_common(1)[0][0])

print(list(my_counter.elements())) # ordered elements 
#comapred to : 
print(list(a))



# Named Tuple
from collections import namedtuple


point=namedtuple("points","x,y")
# Creates a class named "point" with fields "x,y"

point_1=point(1,2)
print(point_1.x)




# Ordered Dictionary : Not used now since normal dictionary also remembers the order of insertion ,
# which is the main use of ordered dict
from collections import OrderedDict
ordered_dict={}
ordered_dict[1]=2
ordered_dict[2]=3
ordered_dict[2]=5 
print(ordered_dict)




# Default dict 
from collections import defaultdict
dict=defaultdict(int) # for anything not there it will return int , i.e. a 0 
dict=defaultdict(float) # for anything not there it will return float , i.e. a 0.0 
dict=defaultdict(list) # for anything not there it will return an empty list , i.e. a []

# dict={1:2}  this makes it a regular dict now , so the default behaviour is lost
dict[2]=109
print(dict[20])




# deque 

from collections import deque
d=deque()
d.append(1)
d.append(2)
list1=[1,2,3]
d.extend(list1)  # similarly we have extend left
d.pop() # by default right most as in lisr
d.popleft()
d.append("abc") # by default right most position as in list
d.appendleft("def")
d.extendleft(list1)  # similarly we have extend left
print(d)

d.rotate(2) # All elements rotate to 2 places to the right 
d.rotate(-2)
print(d)