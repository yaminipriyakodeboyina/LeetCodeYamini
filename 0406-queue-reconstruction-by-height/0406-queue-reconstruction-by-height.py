class Solution:
    def reconstructQueue(self, people: List[List[int]]) -> List[List[int]]:


        '''
        hi -> ki >= hi

        j

        [hi,ki] [hi,ki]

        7       h,k
        '''

        people.sort(key = lambda x: (-x[0], x[1]))
        output = []

        for p in people:
            output.insert(p[1], p)
        
        return output