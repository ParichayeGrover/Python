# lambda arguments: function 
add10=lambda x:x+10 # 1 liner function 
print(add10(5))


list1=[1,2,3]
list2=[4,5,6]

# 1 sorted 

list5=[(1,2),(2,3)]
print(sorted(list5,key=lambda x:x[1]))

list3=sorted(list(map(lambda x,y:x*y,list1,list2)))
print(list3)


# 2 map : ( func,seq)
list1=[1,2,3]
list2=[3,4,5]
list3=[4,5,6]
list4=" ".join(map(str,(map(lambda x,y,z : x*y*z,list1,list2,list3))))
string = str(list3)+" hello"
print(string)
print(list4)


# 3 . Filter : (func,seq)

list1=[1,2,3,4]
print(list(filter(lambda x:x>2,list1)))
print([x for x in list1 if x>2])


# 4 . Reduce : (func,seq)
from functools import reduce
print((reduce(lambda x,y:x*y,list1)))
