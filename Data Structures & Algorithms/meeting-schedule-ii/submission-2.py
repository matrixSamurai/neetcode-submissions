"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    ## Two pointers technique
    ## Create 2 arrays for start and the end time, sort them both
    ## Start the pointer for both start and end array from 0
    ## If the start[s] < end[e], then new room required, add to count
    ## If the end[e] <= start[s], then we know the room is getting empty
    ## and then decresesa the count
    def minMeetingRooms2Pointers(self, intervals: List[Interval]) -> int:

        start = sorted([i.start for i in intervals])
        end = sorted([i.end for i in intervals])

        maxCount = 0
        count = 0
        s = e = 0

        while s < len(intervals):
            if start[s] < end[e]:
                s += 1
                count += 1
                maxCount = max(maxCount, count)
            else:
                e += 1
                count -= 1
        
        return maxCount
    
    ## Heap solution
    ## Sort the arr with the start interval time 
    ## Then keep on pushing to the elelment to the min heap one by one
    ## Pusht the interval.end time, and check if the incoming start time
    ## is less than the top of the min_heap ( the top end time), thn pop
    ## the heap. otherwise add to the heap, and check its length

    def minMeetingRooms(self, intervals : List[Interval]) -> int:

        intervals.sort(key=lambda x: x.start)
        min_heap = []
        res = 0

        for interval in intervals:

            if min_heap and min_heap[0] <= interval.start:
                heapq.heappop(min_heap)
            heapq.heappush(min_heap, interval.end)

            res = max(res, len(min_heap))
        
        return res




        