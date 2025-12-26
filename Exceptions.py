# Everything in notes 
# Making our own exception : 

class thisisexceptionError(Exception):
   # Can do modifications here 
    pass

class value_too_smallError(Exception):
    
    def __init__(self,message,value):
        
        self.message=message
        self.val=value
       
    
# We have just inherited the main exception class in oiur own class and passed it, we just 
# wrapped some of our exceptions within some customised name 

def check(val):
    if val>200:
        raise  thisisexceptionError("Thodi choti value do !")
    if val<10:
        raise value_too_smallError("Ye kya kachra hai ?",val)


try :
    check(3)
    check(300)
except thisisexceptionError as this:
    print(this)
# except value_too_smallError as this:
    print(this)
    print(this.message)    
            