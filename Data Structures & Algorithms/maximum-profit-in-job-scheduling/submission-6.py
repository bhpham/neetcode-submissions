'''
start =  [4,2,4,8,2]
end =    [5,5,5,10,8]
profit = [1,2,8,10,4]

stack = [(start, end, profit)]
intervals = [
(4, 5, 1)
(2, 5, 2)
(4, 5, 8)
...
]
'''

class Solution:
    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:
        intervals = sorted(zip(startTime, endTime, profit))
        cache = {}

        def dfs(i):
            if i == len(intervals):
                return 0
            if i in cache:
                return cache[i]
            
            # don't include
            res = dfs(i + 1)

            # include
            j = i + 1
            while j < len(intervals):
                if intervals[i][1] <= intervals[j][0]:
                    break
                j += 1

            cache[i] = res = max(res, intervals[i][2] + dfs(j))
            return res
        
        return dfs(0)




