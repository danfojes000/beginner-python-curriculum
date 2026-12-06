import random #You must import the random muduale to use random number function

print(random.randint(1, 10)) #Picks a random integer from 1 to 10 (inclisive)

for i in range(10):
    num = random.randint(1, 6) #Picks a random integer from 1 to 6 (inclusive)
    print(num)