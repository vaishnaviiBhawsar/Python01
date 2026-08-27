'''35. Search Insert Position

Given a sorted array of distinct integers and a target value, return the index if the target is found. If not, return the index where it would be if it were inserted in order.

You must write an algorithm with O(log n) runtime complexity.

Example 1:
Input: nums = [1,3,5,6], target = 5
Output: 2

Example 2:
Input: nums = [1,3,5,6], target = 2
Output: 1

Example 3:
Input: nums = [1,3,5,6], target = 7
Output: 4'''

n = int(input("Enter number of elements: "))
nums = []
for i in range (n):
    x = int(input("Enter elements"))
    nums.append(x)

print("Nums =" ,nums)

target = int(input("Enter target value: "))

found = False

for i in range(len(nums)): 
    if target == nums[i] :
        print(i)
        found = True
        break

    elif nums[i] > target :
        print(i)
        found = True
        break

if found == False:
    print(len(nums))

#Leet code 

'''
class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            elif nums[mid] < target:
                left = mid + 1

            else:
                right = mid - 1

        return left''' 