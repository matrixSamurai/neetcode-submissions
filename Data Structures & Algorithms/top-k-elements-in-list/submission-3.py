class Solution:
    def topKFrequentHashHeap(self, nums: List[int], k: int) -> List[int]:

        freq = defaultdict(int)
        heap = []

        for num in nums:
            freq[num] += 1
        
        for key, val in freq.items():
            heapq.heappush(heap, (val, key))
            if len(heap) > k:
                heapq.heappop(heap)
        
        result = []

        while heap:
            result.append(heapq.heappop(heap)[1])
        
        return result
    
    def topKFrequent(self, nums: List[int], k : int) -> List[int]:

        ## We know for sure, that the freq bucket can be atmost n
        ## Using that freq bucket arr

        count = Counter(nums)
        freqArr =  [[] for _ in range(len(nums) + 1)]

        for key, val in count.items():
            freqArr[val].append(key)
        
        result = []
        
        for i in range(len(freqArr) -1, -1 , -1):
            result.extend(freqArr[i])
        
        return result[:k]


        


        


        