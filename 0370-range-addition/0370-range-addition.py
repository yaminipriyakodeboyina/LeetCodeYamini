class Solution:
    def getModifiedArray(self, length: int, updates: List[List[int]]) -> List[int]:
        '''
        length
        updates = [s,e,inc]
        0,0,0

        for star, end, inc un updates:
            total = (end-start+1)*inc
            arr[end] += total
        
        for i in range(1, len(arr)):
            arr[i] - arr[i-1]

        return array



        updates 

        O(updates)*O(n)

        iterate through updates:  O(updates) + O(n)
            add the inc at start
            decrement inc at end+1

        cal presum and update the array with presum

        return array


        '''


        array = [0] * length
        for i in range(len(updates)):
            start, end, inc = updates[i]

            array[start] += inc
            if end+1 < length:
                array[end+1] -= inc

        
        for i in range(1,length):
            array[i] += array[i-1]
        
        return array

        '''
        updates = [[0,1,2],[1,3,5]] length = 4
        [2,7,5,5]

        i   start   end     inc      array
                                        0   1   2   3
        0    0       1      2           2   0   -2  0
        1    1       3      5           2   5   -2  0

        2   5   -2  0    
        2   7   5   5             

        '''
        