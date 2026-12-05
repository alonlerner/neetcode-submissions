class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        res = []

        for word in strs:
            counts = [0] * 26
            for char in word:
                counts[ord(char) - ord('a')] += 1
            key = tuple(counts)
            if key in groups:
                groups[key].append(word)
            else:
                groups[key] = [word]
        
        for key in groups:
            res.append([])
            for word in groups[key]:
                res[-1].append(word)
        
        return res