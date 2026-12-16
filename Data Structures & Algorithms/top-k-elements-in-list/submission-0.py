import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        sorted_nums = sorted(nums)
        counts = {}
      
        run = 1
        
        for i in range(1, len(sorted_nums)) :
            if sorted_nums[i] == sorted_nums[i - 1] : 
                run += 1
            else : 
                counts[sorted_nums[i - 1]] = run 
                run = 1
        counts[sorted_nums[-1]] = run


        heap = []
        for num, freq in counts.items() : 
            heapq.heappush(heap, (freq, num))
            if len(heap) > k : 
                heapq.heappop(heap)
        return [num for freq, num in heap]
        


            

            
        