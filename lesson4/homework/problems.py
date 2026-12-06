import random

# Problem 1
# Create a list of 3 operating systems.
# Print the last one using len().
# Then reverse the list and print it.

operating_sytems = ["Windows", "MacOS", "Chrome"]
print(operating_sytems[len(operating_sytems) - 1])
operating_sytems.reverse()
print(operating_sytems)

# Problem 2
# Create a list of 4 school subjects.
# Print the second subject.
# Then sort them alphabetically and print the result.

subjects = ["Math", "Physical Education", "ELA", "Social Studies"]
print(subjects[1])
subjects.sort()
print(subjects)

# Problem 3 
# Create a list of 5 error codes.
# Print how many there are.
# Then use a for loop to print each error code.

error_codes = ["303", "404", "1016", "403", "502"]

print(len(error_codes))

for code in error_codes:
    print(code)

# Problem 4 
# Create a list of 2 programming languages.
# Print a random one.
# Then append another language and print the list.

languages = ["Python", "JavaScript"]
print(random.choice(languages))

languages.append("C++")
print(languages)

# Problem 5
# Create a list of 6 passwords.
# Print the one in the middle using len().
# Then remove the first password in the list and print it.

passwords = ["alpha123", "bravo456", "charlie789", "delta101", "echo202", "foxtrot303"]

middle_password = passwords[len(passwords) // 2]
print(middle_password)

first_password = passwords.pop(0)
print(first_password)
