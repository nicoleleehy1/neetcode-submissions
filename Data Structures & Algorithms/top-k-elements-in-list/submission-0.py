class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #eg. [1, 2, 2, 3, 3]
        count = defaultdict(int)
        for num in nums:
            count[num] +=1
        
        #eg. 1 -> 1; 2 -> 2; 3 -> 2 [elem, freq]
        arr = []
        for n, c in count.items():
            arr.append([c, n])
        #eg. [[1, 1], [2, 2], [2, 3]]
        arr.sort(reverse=True) #sort by freq

        result = []
        for i in range(k):
            result.append(arr[i].pop(1))
        return result



        