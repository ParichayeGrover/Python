import random 

print(random.uniform(1,10)) 
# A random float 
print(random.randint(1,10)) 
# A random int , includes upper bound 

print(random.randrange(1,10))
# A random int , doesn't include upper bound 

print(random.normalvariate(0,1))
# A random number inside normal distribution with mean 0 and variance 1. 

a = [1,2,3,4]
print(random.choice(a))
# Any random from a 

print(random.sample(a,3))
# A random sample of 3 elements from 'a', without any repetition

print(random.choices(a,k=3))
# A random sample of 3 elements from 'a', may have repetition of elements too.

random.shuffle(a)
# Shuffles the elements of 'a' inplace. 
print(a)


# These are all pseudo-random operations , since these can be regenerated.
print("Hello")

random.seed(1)
# perform a set of random operations 
print(random.random())
print(random.randint(1,10))

print(random.random())
print(random.randint(1,10))

random.seed(1) # Now again if we perform the same set of operations , ans will be same 

print(random.random())
print(random.randint(1,10))

print(random.random())
print(random.randint(1,10))




# Non - reproducable way : 

import secrets

print(secrets.randbits(4)) # Any random number between 0000 -> 1111 , converted into decimal 

a=[1,2,3]
print(secrets.choice(a))