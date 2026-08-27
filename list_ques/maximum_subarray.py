'''53. Maximum Subarray

Given an integer array nums, find the subarray with the largest sum, and return its sum.


Example 1:

Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6
Explanation: The subarray [4,-1,2,1] has the largest sum 6.
Example 2:

Input: nums = [1]
Output: 1
Explanation: The subarray [1] has the largest sum 1.
Example 3:

Input: nums = [5,4,-1,7,8]
Output: 23
Explanation: The subarray [5,4,-1,7,8] has the largest sum 23.
 '''

'''n = int(input("Enter number of elements: "))
nums = []
for i in range(n):
    x = int(input("Enter elemts"))
    nums.append(x)

print(nums)'''

nums = [-2,1,-3,4,-1,2,1,-5,4]
longest = nums[0]
for i in range(len(nums)):
    for j in range(i+1,len(nums)+1):
        if sum(nums[i:j])>longest:
            longest = sum(nums[i:j])

print(longest)




                                  