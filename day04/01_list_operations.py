nums = [10,20,4,45,99,20,10]
list2 = [100,200]

print("Sum:",sum(nums))
print("Max:",max(nums),"Min:",min(nums))

unique_nums = list(set(nums))
print("No duplicates:",unique_nums)

unique_nums.sort()
print("Second largest:",unique_nums[-2])

merged = nums + list2
print("Merged:",merged)

rotated = nums[2:] + nums[:2]
print("Rotated by 2:",rotated)