class Solution:
    def kthSmallest(self, matrix: List[List[int]], k: int) -> int:

        '''
        r,c = index//cols, index%cols

        use binary search left = 0 right = rowss*cols-1
        return mid if matric[r][c] == 

        1,5,9
        10,11,13
        12,13,15
        '''

        minheap = []
        n = len(matrix)
        for r in range(min(k,n)):
            heapq.heappush(minheap,(matrix[r][0], r, 0))

        heapq.heapify(minheap)
        
        while k != 0 and minheap:
            val, r, c = heapq.heappop(minheap)
            if c < n-1:
                heapq.heappush(minheap, (matrix[r][c+1], r, c+1))
            k -= 1
        return val


        