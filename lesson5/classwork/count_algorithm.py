animals = ["cat", "tiger", "dog", "cat", "cat", "flamingo"]
print(animals)

count = 0
for i in range(len(animals)): #go through each item in the list
    item = animals[i]
    if item == "cat": #check if item "cat", if it is, add 1 to counter
        count = count + 1

print(count)