class Solution:
    def reconstructQueue(self, people: List[List[int]]) -> List[List[int]]:


        '''
        hi, ki. 

        k oether people whose height >=hi

        queue


        7,0 4,4. 7,1

        [7,0],[4,4],[7,1],[5,0],[6,1],[5,2]

        [5,0][7,0],[6,1][7,1][5,2][4,4]






        '''


        people.sort(key = lambda x:(-x[0],x[1]))
        result = []
        for person in people:
            result.insert(person[1], person)
        return result

