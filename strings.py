str="Hello ! world"
print(str.replace("!","")) # not inplace
str=str.split(" ! ")
print(str)

#converting back into string : best way 

str=" ".join(str)
print(str)


#string formatting 
a=1 
b=6
c=3.1456667
# 1. Using %
statement = """By default python gives %d \
decimal places eg. {%.2f}""" % (b, c)


dict={"name":"Parichaye"}
print("My name is %(name)s"%dict) # for telling key which is to be taken from same data structure 
print(statement)

# 2. Using .format()

statement2="""I can leave blank spaces for \
{} and {:.7f}""".format(a,c)
print(statement2)


# 3. using f-strings

statement3=f"""The value of float is {c:.2f}"""
print(statement3)
