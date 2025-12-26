list1=[1,2,3,4]
list2=[1,2,3,4]
list3=[i+j for i,j in zip(list1,list2)]
print(list3)

dict=dict(zip(list1,list2))
print(dict)


list4=[1,2,3]*10
print(list4)

