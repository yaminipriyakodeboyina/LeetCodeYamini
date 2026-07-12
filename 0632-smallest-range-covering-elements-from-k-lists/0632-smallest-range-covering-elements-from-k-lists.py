class Solution:
    def smallestRange(self, nums: List[List[int]]) -> List[int]:


        min_heap = []
        curr_max = float("-inf")
        curr_min = float("inf")
        for i in range(len(nums)):
            heapq.heappush(min_heap, (nums[i][0], i, 0))
            curr_max = max(curr_max, nums[i][0])
            curr_min = min(curr_min, nums[i][0])
        
        min_range = curr_max-curr_min
        best_min = curr_min
        best_max = curr_max
        # list_dict = defaultdict(int)
        # min_val, max_val = float("inf"), float("-inf")
        while min_heap:
            curr_min, i, j = heapq.heappop(min_heap)
            curr_range = curr_max - curr_min
            if curr_range < min_range:
                best_min = curr_min
                best_max= curr_max
                min_range = curr_range
            if j == (len(nums[i])-1):
                break
            heapq.heappush(min_heap,(nums[i][j+1],i,j+1))
            curr_max= max(curr_max, nums[i][j+1])
            
        
        
        return [best_min, best_max]