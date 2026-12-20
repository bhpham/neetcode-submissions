'''
input: s = "catsincars", wordDict = ["cats", "cat", "sin", "in", "cars]
output: ["cats in cars", "cat sin cars"]
My approach is using backtracking to find substrings existed in the wordDictionary; then optimize it with a cache for every substring so we
dont need to re-cache it
'''

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        wordSet = set(wordDict)
        cache = {}

        def backtrack(i):
            if i == len(s):
                return [""]
            if i in cache:
                return cache[i]

            res = []
            for j in range(i, len(s)):
                w = s[i:j + 1]
                if w not in wordSet:
                    continue

                string = backtrack(j + 1)
                if not string:
                    continue

                for substr in string:
                    sentence = w
                    if substr:
                        sentence += " " + substr
                    res.append(sentence)
            
            cache[i] = res
            return res

        return backtrack(0)


'''
TC: O(m * n * k) where m is size of input string s, n is words in dictionary, and k is maximum length of each word
SC: O(m * k) 
'''
