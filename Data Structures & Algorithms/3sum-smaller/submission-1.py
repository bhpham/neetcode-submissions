'''
Questions:
1/ are we only given the integers?
2/ is all values unique aka distinct?

The straight forward approach is sorting first, 
then iteraring to the input array with two pointers approach

[-2, 0, 3]
[-2, 0, 1]
TC: O(n^2)
SC: O(n)
'''

class Solution:
    def threeSumSmaller(self, nums: List[int], target: int) -> int:
        nums.sort()     # sorted in ASC
        res = 0

        for i in range(len(nums) - 2):
            l, r = i + 1, len(nums) - 1
            while l < r:
                threeSum = nums[i] + nums[l] + nums[r]
                if threeSum >= target:
                    r -= 1    
                else:   # found triplets
                    res += r - l
                    l += 1

        return res

''' dry run
nums = [-2, 0, 1, 3]
i = 1 
l = 2
r = 3
loop:
    3sum = 1, 2, -1
    res = 2
    l = 3
    r = 2
res = 2
'''

