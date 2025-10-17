nums=[2,3,5,7]
print(nums)
print(nums[2])
nums[2]=100
print(nums)
lst=[1,2,2,3,3,4]
print(lst)
nums.append(56)
print("append",nums)
nums.extend([3,4,5])
print(nums)
nums.insert(0,1000)
print(nums)
#removing elements
nums.remove(1000)
print(nums)
nums.pop(4)
print(nums)
print(nums.count(100))
print("index position:",nums.index(100))
nums.clear()
print (nums)
