class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        n = len(nums)
        smallest = min(nums)
        seen = [False] * n
        
        for num in nums:
            idx = num - smallest
            if idx >= n or seen[idx]:
                return False
            seen[idx] = True 
            
        return True
#TC: O(n)
#SC: O(n) as we used a hashset