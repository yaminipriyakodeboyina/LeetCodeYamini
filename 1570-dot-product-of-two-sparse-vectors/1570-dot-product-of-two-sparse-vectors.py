class SparseVector:
    def __init__(self, nums: List[int]):
        self.list = nums
        

    # Return the dotProduct of two sparse vectors
    def dotProduct(self, vec: 'SparseVector') -> int:
        
        list1  = self.list
        list2 =  vec.list
        n1= len(list1)
        n2 = len(list2)
        i,j =0,0
        total_sum = 0
        while i< n1 and j < n2:
            total_sum += list1[i]*list2[j]
            i+=1
            j+=1
        return total_sum
        

# Your SparseVector object will be instantiated and called as such:
# v1 = SparseVector(nums1)
# v2 = SparseVector(nums2)
# ans = v1.dotProduct(v2)