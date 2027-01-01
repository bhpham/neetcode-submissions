class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        smallest = min(nums)
        numSet = set()
        
        for n in nums:
            if n < smallest or n > smallest + len(nums) - 1 or n in numSet:
                return False
            numSet.add(n)
            
        return True