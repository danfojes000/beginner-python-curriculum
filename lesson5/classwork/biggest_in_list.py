nums = [5, 9, 1, 3, 6, 1, 2]
print(nums)

biggest = nums[0]  # Start by assuming the first item is the biggest
for i in range(len(nums)):  # Go through each item in the list
    if nums[i] > biggest:  # If we find something bigger, update our guess
        biggest = nums[i]

print(biggest)