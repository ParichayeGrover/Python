import functools


#Without decorators 
def wrapper(func,*args,**kwargs):
    def wrapper_func(*args,**kwargs):
        result=func(*args,**kwargs)
        print("Wrapper function done. ")
        return result
    return wrapper_func(*args,**kwargs)


def function(val):
    return val+5

print(wrapper(function,2))


#Using decorators : 

def wrapper(func,*args,**kwargs):
    def wrapper_func(*args,**kwargs):
        result=func(*args,**kwargs)
        print("Wrapper function done. ")
        return result
    return wrapper_func

@wrapper
def function(val):
    return val+5

print(function(2))



def check(func):
    # @functools.wraps(func)
    def wrap():
        print("Hello")
        
        result=func()
        return ("Done",result)
    return wrap

@check
def lets():
    print("Hi")
    return "ok"
# When we do this , we are actually calling the wrap(), which 
# has modified our func, so the return value will be of wrap not func
print(lets())
print(lets.__name__) # wrap 


# To preserve the original identity we can use the functools decorator then it will print lets




# Class Decorators : 

class check :
    def __init__(self,func):
        self.func=func
        self.num=0
    
    def __call__(self,*args,**kwargs):
        print("Wrapper is being called now !")
        self.num+=1
        self.func()
        return (f"The number of calls for deorator are {self.num}")
    

@check   # Due to this lets=check(lets) now lets is instance of the check class 
def lets(): # Equivalent to an object calling itself as a function that is when __call__ is executed
    print("This is the main lets function ") 

lets()               
print(lets())               