import random

animals = ["cat", "dog", "rabbit", "hamster", "parrot"]

length = len(animals)

random_index = random.randint(0, length - 1) # Generate a random valid index

random_animal = animals[random_index]
print(random_animal)