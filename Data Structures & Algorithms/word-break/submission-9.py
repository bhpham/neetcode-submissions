'''
input: s = "racecar" , wordDict = ["race", "car"]
output: return bool: true/false

My approach is using backtracking until reaching all 
letters existed in the wordDict list
'''


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = [False] * (len(s) + 1)
        dp[len(s)] = True
        
        for i in range(len(s) - 1, -1, -1):
            for w in wordDict:
                if (i >= 0 and (i + len(w)) <= len(s) and
                    s[i:i + len(w)] == w):
                    dp[i] = dp[i + len(w)]
                if dp[i]:
                    break
        
        return dp[0]

'''Dry run 
dp[8] = true
dp[7] = false
dp[6] = false
dp[5] = false
dp[4] = true
dp[3] = false
dp[2] = false
dp[1] = false
dp[0] = true
return dp[0]: true
TC: O(s * k) where s is the lenght of input string s and k is maximum length of word in dictionary
SC: O(s)
'''
            
            