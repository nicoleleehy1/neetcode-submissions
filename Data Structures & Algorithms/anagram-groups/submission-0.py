class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramsHashmap = defaultdict(list)

        for word in strs:
            count = [0] * 26 #initialize new list of alphabet counts
            for char in word:
                count[ord(char) - ord('a')] +=1
            # creates list eg. happy = [1, 0, 0, ... 1, 0, ..., 2, ..., 1, 0]
            anagramsHashmap[tuple(count)].append(word) #key cannot be list, must be tupule
        return list(anagramsHashmap.values())