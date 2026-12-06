'''
Questions:
1/ are we only given integers?
2/ are they sorted?
My straight forward approach is we should sort it
after sorting, I 
-> nums = [-4, -1, -1, 0, 1, 2]

res = [[-1, -1, 2], [-1, 0, 1]]
TC: O(n * log(n))
SC: O(n)
'''

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()     # sorting in asc
        res = []
        
        for i, a in enumerate(nums):
            if i > 0 and nums[i - 1] == a:
                continue
            
            l, r = i + 1, len(nums) - 1
            while l < r:
                threeSum = nums[i] + nums[l] + nums[r]
                if threeSum < 0:
                    l += 1
                elif threeSum > 0:
                    r -= 1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                        

        return res