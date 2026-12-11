class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}

        
        for word in strs:
            letters = [0]*26
            for c in word:
                letters[ord(c)-ord('a')] += 1
            key = tuple(letters)
            if key in anagrams:
                anagrams[key].append(word)
            else:
                anagrams[key] = [word]
        return list(anagrams.values())
                