class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        import heapq

        freq = {}
        heap = []

        for num in nums :
            freq[num] = freq.get(num,0) + 1

        for num,count in freq.items():
            heapq.heappush(heap, (count,num))
            if len(heap) > k:
                heapq.heappop(heap)

        return [item[1] for item in heap]