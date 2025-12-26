# 1. Product
from itertools import product
a=[1,2]
b=[3,4]
c=product(a,b, repeat=1)
print(list(c))
d=product(a,b,repeat=2)
print(list(d))

#2. Permutations
from itertools import permutations
a=[1,2,3]
print(f"Permutations are {list(permutations(a,3))}")  # the second param is the length of the permutation

# Similarly for combinations 

# 3. Combinations with replacement 

from itertools import combinations_with_replacement
print(f"Combinations with replacement : {list(combinations_with_replacement(a,2))}")


# 4. Accumulate 
from itertools import accumulate
print(a)
print(list(accumulate(a))) # 1, 1+2, 3+3
import operator
print(list(accumulate(a,operator.mul))) 


# 5 . Groupby
from itertools import groupby 
def func(x):
    return dict[x]==3

a=[1,2,3,4,5,6]
group=groupby(a,key=func)
for i,j in group:
    print(i,list(j))
    
dict={1:2,2:3,3:3}
group=groupby(dict,key=func)
for i,j in group:
    print(i,list(j))        
    
    
# 6. infinite iterators : 
from itertools import count, cycle, repeat
for i in count(10):  
    break
      # starts from 10 to infinity 


a=[1,2,3]
for i in cycle(a): # cycles 1,2,3 again and again 
    break
    print(i)     

for i in repeat(1) :
    break # i is 1 for infinite times 
for i in repeat(1,2):
    print(i)     # repeats i as 1 for 2 times 